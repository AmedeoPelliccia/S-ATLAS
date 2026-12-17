"""S-ATLAS WD07 · bounded L-BREX interpreter for retrospective tests only.

No scripting, implicit coercion, external lookups, writes, authorisation or signing.
The caller supplies an independently selected test profile and typed facts.
"""
from __future__ import annotations
from decimal import Context, Decimal, localcontext
from copy import deepcopy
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


QUANTITATIVE = {"lte_qty": 3, "gte_qty": 3, "within_band": 4}
ARITY = {"present": 2, "unique": 2, "eq": 3, "same": 3, "all_same": 3,
         **QUANTITATIVE}
NUMBER = re.compile(r"-?(?:0|[1-9][0-9]{0,11})(?:\.[0-9]{1,24})?")
UNITS = ("mm", "m/s2", "%RH")


def quantity(obj):
    """Parse a bounded, exact quantity. Unit conversions belong in a separate mapping."""
    require(type(obj) is dict and set(obj) == {"value", "unit"}, "expected exactly value and unit")
    require(text(obj["value"]) and NUMBER.fullmatch(obj["value"]), "invalid fixed-point decimal")
    require(obj["unit"] in UNITS, "unknown unit")
    return Decimal(obj["value"]), obj["unit"]


def check_predicate(p):
    require(type(p) is list and len(p) >= 2 and text(p[0]) and field(p[1]), "bad predicate")
    op = p[0]
    require(op in ARITY, "unknown operator")
    require(len(p) == ARITY[op], "wrong arity")
    if op in QUANTITATIVE:
        limits = [quantity(b) for b in p[2:] if not field(b)]
        if len(limits) == 2:
            (lo, lu), (hi, hu) = limits
            require(lu == hu and lo <= hi, "inconsistent band")
    elif len(p) == 3:
        require(scalar(p[2]) if op == "eq" else field(p[2]), "invalid operand")


def dependencies(p):
    if p[0] in QUANTITATIVE:
        return [k for k in p[1:] if field(k)]
    if p[0] in ("same", "all_same"):
        return p[1:3]
    return p[1:2]


def _bounds(p):
    """Return the lower and upper operands of a checked quantitative predicate."""
    if p[0] == "lte_qty":
        return None, p[2]
    if p[0] == "gte_qty":
        return p[2], None
    return p[2], p[3]


def _measure(p, data, quantities):
    key = p[1]
    value, unit = quantity(data[key])

    def resolve(bound):
        if bound is None:
            return None
        limit, expected = quantity(data[bound] if field(bound) else bound)
        require(expected == unit, "unit mismatch")
        return limit

    lower, upper = map(resolve, _bounds(p))
    require(lower is None or upper is None or lower <= upper, "inverted band limits")
    # At most 12 integer + 24 fractional digits, plus one carry. Never round a decision.
    with localcontext(Context(prec=40, Emin=-100, Emax=100)):
        distances = []
        if upper is not None:
            distances.append(upper - value)
        if lower is not None:
            distances.append(value - lower)
        margin = min(distances)
        passed = margin >= 0
        if margin.is_zero():
            margin = margin.copy_abs()
        quantities.append(dict(field=key, unit=unit, value=format(value, "f"),
                               lower=None if lower is None else format(lower, "f"),
                               upper=None if upper is None else format(upper, "f"),
                               margin=format(margin, "f"),
                               state="WITHIN" if passed else "OUTSIDE"))
    return passed


def _compare(p, data, quantities):
    op, key, *rest = p
    value = data[key]
    if op in QUANTITATIVE:
        return _measure(p, data, quantities)
    if op == "present":
        require(text(value), "expected a non-blank string")
        return True
    if op == "unique":
        require(type(value) is list and all(text(v) for v in value), "expected an array of strings")
        return unique_list(value)
    other = rest[0] if op == "eq" else data[rest[0]]
    if op == "all_same":
        require(type(value) is list and scalar(other) and
                all(scalar(v) and type(v) is type(other) for v in value), "array type mismatch")
        return bool(value) and all(same(v, other) for v in value)
    require(scalar(value) and type(value) is type(other), "scalar type mismatch")
    return same(value, other)


def _missing(value):
    return value is None or (type(value) is str and not value.strip())


def test(p, data):
    """Boolean helper for single checked predicates. Use evaluate to retain diagnostic detail."""
    check_predicate(p)
    if any(_missing(data.get(k)) for k in dependencies(p)):
        return False
    try:
        return _compare(p, data, [])
    except Invalid:
        return False


def _consistent(rules):
    """Check scalar equality classes and literal quantity intervals across selected gates."""
    parent = {}

    def find(key):
        parent.setdefault(key, key)
        while parent[key] != key:
            parent[key] = parent[parent[key]]
            key = parent[key]
        return key

    literals = []
    units, lowers, uppers = {}, {}, {}
    for rule in rules:
        for p in rule["check"]:
            if p[0] == "same":
                left, right = find(p[1]), find(p[2])
                parent[max(left, right)] = min(left, right)
            elif p[0] == "eq":
                literals.append((p[1], p[2]))
            elif p[0] in QUANTITATIVE:
                # same() compares scalars only. Intersect by exact quantity field.
                key = p[1]
                lower, upper = _bounds(p)
                for bound, limits, tightest in ((lower, lowers, max), (upper, uppers, min)):
                    if bound is None or field(bound):
                        continue
                    value, unit = quantity(bound)
                    require(units.setdefault(key, unit) == unit,
                            "incompatible literal units for " + key)
                    limits[key] = tightest(limits.get(key, value), value)
                if key in lowers and key in uppers:
                    require(lowers[key] <= uppers[key], "empty literal interval for " + key)
    values = {}
    for key, value in literals:
        root = find(key)
        require(same(values.setdefault(root, value), value),
                "incompatible constant requirements for " + root)


class Profile:
    priorities = ("PASS", "HOLD", "BLOCK")

    def __init__(self, raw: bytes, expected_sha256: str):
        require(sha(raw) == expected_sha256, "profile hash mismatch")
        spec = parse(raw)
        exact(spec, "format id revision mode layers gates rules")
        require(spec["format"] == "L-BREX/0.7" and spec["mode"] == "REPLAY_ONLY",
                "invalid format or execution mode")
        require(text(spec["id"]) and text(spec["revision"]), "profile identity")
        require(unique_list(spec["layers"]), "layer catalogue")
        require(type(spec["rules"]) is list and spec["rules"], "empty rule set")
        self.sha256 = expected_sha256
        self.id = spec["id"]
        self.revision = spec["revision"]
        self.rules = {}
        for rule in spec["rules"]:
            exact(rule, "id revision title layer owner decisions state check on_false on_missing reason")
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
            require(rule["on_missing"] in ("HOLD", "BLOCK"), "invalid missing evidence effect")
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
        rules = [self.rules[i] for i in selected]
        _consistent(rules)
        return rules

    def evaluate(self, gates, facts):
        require(type(facts) is dict, "fact set")
        results = []
        for rule in self._select(gates):
            observed = {k: facts.get(k) for p in rule["check"] for k in dependencies(p)}
            missing = sorted(k for k, v in observed.items() if _missing(v))
            failed, unassessed, invalid, quantities = [], [], [], []
            for p in rule["check"]:
                if any(k in missing for k in dependencies(p)):
                    unassessed.append(p)
                    continue
                try:
                    if not _compare(p, observed, quantities):
                        failed.append(p)
                except Invalid as exc:
                    invalid.append(f"{p[0]}({', '.join(dependencies(p))}): {exc}")
                    unassessed.append(p)

            effects, reasons = ["PASS"], []
            if missing:
                effects.append(rule["on_missing"])
                reasons.append("Missing evidence: " + ", ".join(missing))
            if invalid:
                effects.extend(("HOLD", rule["on_missing"]))
                reasons.append("Invalid evidence: " + ", ".join(invalid))
            if failed:
                effects.append(rule["on_false"])
                reasons.append(rule["reason"])
            state = max(effects, key=self.priorities.index)
            reason = " | ".join(reasons) or "All predicates satisfied for this check."
            results.append(dict(id=rule["id"], revision=rule["revision"], title=rule["title"],
                                layer=rule["layer"], owner=rule["owner"], state=state,
                                decisions=rule["decisions"], observed=observed, missing=missing,
                                predicates=rule["check"], failed=failed, unassessed=unassessed,
                                invalid=invalid, quantities=quantities, reason=reason))
        overall = max((item["state"] for item in results), key=self.priorities.index)
        return overall, deepcopy(results)
