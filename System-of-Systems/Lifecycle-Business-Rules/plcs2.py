"""S-ATLAS WD06 · bounded L-BREX interpreter for retrospective tests only.

No scripting, implicit coercion, external lookups, writes, authorisation or signing.
The caller supplies an independently selected test profile and typed facts.
"""
from __future__ import annotations
import hashlib
import json
import re


class Invalid(ValueError):
    """Stop the run. Absence of a valid result is never clearance."""


def require(ok, message):
    if not ok:
        raise Invalid(message)


def _unique(items):
    result = {}
    for key, value in items:
        require(key not in result, "duplicate JSON key: " + key)
        result[key] = value
    return result


def _invalid(token):
    raise Invalid("unsupported number: " + token)


def parse(raw):
    return json.loads(raw.decode("utf-8"), object_pairs_hook=_unique,
                      parse_float=_invalid, parse_constant=_invalid)


def canonical(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, allow_nan=False,
                      separators=(",", ":")).encode("utf-8")


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def digest(obj):
    return sha(canonical(obj))


def exact(obj, names):
    require(type(obj) is dict and set(obj) == set(names.split()), "missing or extra field")


def text(value):
    return type(value) is str and bool(value.strip())


def scalar(value):
    return text(value) or type(value) in (bool, int)


def unique_list(values):
    return (type(values) is list and bool(values) and all(text(v) for v in values)
            and len(set(values)) == len(values))


def field(name):
    return text(name) and re.fullmatch(r"[a-z][a-z0-9_]*", name)


def same(a, b):
    return scalar(a) and type(a) is type(b) and a == b


def check_predicate(p):
    require(type(p) is list and len(p) in (2, 3) and text(p[0]) and field(p[1]), "bad predicate")
    op = p[0]
    require(op in ("eq", "same", "all_same", "present", "unique"), "unknown operator")
    require(len(p) == (2 if op in ("present", "unique") else 3), "wrong arity")
    if len(p) == 3:
        require(scalar(p[2]) if op == "eq" else field(p[2]), "invalid operand")


def dependencies(p):
    return p[1:3] if p[0] in ("same", "all_same") else p[1:2]


def test(p, data):
    op, key, *rest = p
    value = data.get(key)
    if op == "present":
        return text(value)
    if op == "unique":
        return unique_list(value)
    if op == "eq":
        return same(value, rest[0])
    other = data.get(rest[0])
    if op == "same":
        return same(value, other)
    if op == "all_same":
        return type(value) is list and bool(value) and all(same(v, other) for v in value)
    raise Invalid("unknown operator")


class Profile:
    priorities = ("PASS", "HOLD", "BLOCK")

    def __init__(self, raw: bytes, expected_sha256: str):
        require(sha(raw) == expected_sha256, "profile hash mismatch")
        spec = parse(raw)
        exact(spec, "format id revision mode layers gates rules")
        require(spec["format"] == "L-BREX/0.6" and spec["mode"] == "REPLAY_ONLY",
                "invalid format or execution mode")
        require(text(spec["id"]) and text(spec["revision"]), "profile identity")
        require(unique_list(spec["layers"]), "layer catalogue")
        require(type(spec["rules"]) is list and spec["rules"], "empty rule set")
        self.sha256 = expected_sha256
        self.id = spec["id"]
        self.revision = spec["revision"]
        self.rules = {}
        for rule in spec["rules"]:
            exact(rule, "id revision title layer owner decisions state check on_false reason")
            code = rule["id"]
            require(text(code) and re.fullmatch(r"LB-[0-9]{3}", code)
                    and code not in self.rules, "rule identity collision")
            require(all(text(rule[k]) for k in ("revision", "title", "owner", "reason")),
                    "missing governance metadata")
            require(rule["layer"] in spec["layers"] and rule["state"] == "TEST_ONLY",
                    "unknown layer or unapproved execution class")
            require(unique_list(rule["decisions"]) and all(
                re.fullmatch(r"SAT-DP-[0-9]{3}", d) for d in rule["decisions"]), "decision references")
            require(type(rule["check"]) is list and rule["check"], "empty predicate")
            require(rule["on_false"] in ("HOLD", "BLOCK"), "invalid failure effect")
            for item in rule["check"]:
                check_predicate(item)
            self.rules[code] = rule
        self.gates = spec["gates"]
        require(type(self.gates) is dict and self.gates, "no gates")
        used = set()
        for gate, ids in self.gates.items():
            require(text(gate) and unique_list(ids) and set(ids) <= self.rules.keys(),
                    "bad gate, duplicate or unresolved rule")
            used.update(ids)
            self._select([gate])
        require(used == self.rules.keys(), "orphan rule")

    def _select(self, gates):
        require(unique_list(gates) and set(gates) <= self.gates.keys(), "unknown or empty selection")
        selected = sorted({i for g in gates for i in self.gates[g]})
        values = {}
        for i in selected:
            for p in self.rules[i]["check"]:
                if p[0] == "eq":
                    require(same(values.setdefault(p[1], p[2]), p[2]),
                            "incompatible constant requirements for " + p[1])
        return [self.rules[i] for i in selected]

    def evaluate(self, gates, facts):
        require(type(facts) is dict, "fact set")
        results = []
        for rule in self._select(gates):
            observed = {k: facts.get(k) for p in rule["check"] for k in dependencies(p)}
            missing = sorted(k for k in observed if k not in facts or facts[k] is None)
            failures = [p for p in rule["check"] if not test(p, facts)]
            state = rule["on_false"] if failures else "PASS"
            if missing and state == "HOLD":
                reason = "Missing evidence: " + ", ".join(missing)
            else:
                reason = rule["reason"] if failures else "All predicates satisfied for this check."
            results.append(dict(id=rule["id"], revision=rule["revision"], title=rule["title"],
                                layer=rule["layer"], owner=rule["owner"], state=state,
                                decisions=rule["decisions"], observed=observed, missing=missing,
                                predicates=rule["check"], failed=failures, reason=reason))
        overall = max((item["state"] for item in results), key=self.priorities.index)
        return overall, results
