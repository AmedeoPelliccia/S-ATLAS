"""Read the frozen X21 drafts independently. No authorisation or XML writes.

Only the two specified installations and the literal conjunctions used in
their Issue 6 illustrative data are supported. This checks local provenance,
identity, applicability and content. It is not a general S1000D validator.
"""
import json
from hashlib import sha256
from pathlib import Path
from xml.etree import ElementTree as ET

X21 = Path(__file__).resolve().parent.parent / "x21"
CURRENT = X21 / "output/csdb/current"
ACT = "DMC-AMPEL360-A-00-00-0000-00A-00WA-D_000-01_EN-US.XML"
PCT = "DMC-AMPEL360-A-00-00-0000-00A-00PA-D_000-02_EN-US.XML"
CASES = {"003": ("STD", "I", "A"), "004": ("CUSTOM", "L", "B")}
LOCK = "4b30522af5ad37dadc079c08eb03ae8b6c9494be002aa078c13707e1ecef3e01"
MANIFEST = "eadb6d9de5f106d5340cb3d572362d2a022fd1d5f1db274fc6f93528cbce9af3"
STATUS = "identAndStatusSection/dmStatus/"


def _index(path, pin):
    raw = (X21 / path).read_bytes()
    if sha256(raw).hexdigest() != pin:
        raise ValueError(f"Unrecognised X21 index: {path}")
    return json.loads(raw)


def _one(items):
    item, = items
    return item


def _engineering(msn, series, key, src):
    """Join the support occurrence twice, once for each independent relation."""
    base, stack = src["baseline"], src["stack_" + key]
    option, decision, catalog, plm, stress = (
        src[name + "_" + series] for name in ("cabin", "disposition", "catalog", "plm", "stress"))
    scope = dict(baseline=base["id"], baseline_revision=base["revision"], series=series,
                 msns=option["msns"], stack=stack["id"], stack_revision=stack["revision"],
                 cabin=option["profile"]["id"], station="PACK-01")
    if not (msn in option["msns"] == decision["msns"] and decision["scope"] == option["series"] == series
            and decision["choice"] == stack["id"] and decision["publish"] is False
            and decision["purpose"] == "AUTHORISE_DRAFT_ONLY" and stack["baseline"] == base["id"]
            and stack["topic"] == "21-50" and catalog["owner"] == "CM"
            and all(r["scope"] == scope and r["status"] == "SIMULATED_ACCEPTED"
                    for r in (catalog, plm, stress))):
        raise ValueError("configuration")

    def resolve(ptr):
        return _one(n for n in catalog["nodes"] if all(n[f] == ptr[f] for f in ("id", "occurrence", "revision")))

    support = resolve(plm["subject"])
    if (plm["subject"] != stress["subject"]
            or (support["id"], support["revision"]) != (stack["support_id"], stack["support_revision"])):
        raise ValueError("support")

    def target(record, owner, relation):
        if not (record["direct"] is True and record["owner"] == owner and record["relation"] == relation
                and record["purpose"] == "COOLING_PACK_SUPPORT_LOADS"):
            raise ValueError("relationship")
        return resolve(_one(record["targets"]))

    nha = target(plm, "PLM", "PART_OF")
    receiver = target(stress, "STRESS", "TRANSFERS_LOAD_TO")
    name = "NHA" if nha == receiver else receiver["name"]
    return dict(bracket=stack["part_number"], support=support["id"], cabin=scope["cabin"],
                occurrence=support["occurrence"], nha=nha["name"], nha_id=nha["id"],
                receiver=receiver["name"], receiver_id=receiver["id"], nha_is_receiver=nha == receiver,
                expected_sentence=f"The support transfers the cooling pack loads to the {name}.")


def _dmc(node, path):
    attrs = _one(node.findall(path)).attrib
    return ("DMC-{modelIdentCode}-{systemDiffCode}-{systemCode}-{subSystemCode}{subSubSystemCode}-"
            "{assyCode}-{disassyCode}{disassyCodeVariant}-{infoCode}{infoCodeVariant}-{itemLocationCode}"
            ).format(**attrs)


def _identity(root):
    ident = _one(root.findall("identAndStatusSection/dmAddress/dmIdent"))
    issue = _one(ident.findall("issueInfo"))
    lang = _one(ident.findall("language"))
    qa = _one(root.findall(STATUS + "qualityAssurance/*")).tag
    return dict(dmc=_dmc(ident, "dmCode"), issue="{issueNumber}-{inWork}".format(**issue.attrib),
                language="{languageIsoCode}-{countryIsoCode}".format(**lang.attrib).upper(), qa=qa)


def _identities(act, pct, dm, filename, result):
    result.update(_identity(dm))
    for root, name in ((act, ACT), (pct, PCT), (dm, filename)):
        info = _identity(root)
        if (root.tag != "dmodule" or info["qa"] != "unverified"
                or "{dmc}_{issue}_{language}.XML".format(**info) != name):
            return False
    act_ref = STATUS + "applicCrossRefTableRef/dmRef/dmRefIdent/dmCode"
    pct_ref = "content/applicCrossRefTable/productCrossRefTableRef/dmRef/dmRefIdent/dmCode"
    return (_dmc(dm, act_ref) == _dmc(pct, act_ref) == ACT.split("_")[0]
            and _dmc(act, pct_ref) == _dmc(act, "content/refs/dmRef/dmRefIdent/dmCode") == PCT.split("_")[0])


def _applicable(act, pct, dm, result):
    expected = dict(series=result["series"], mountCode=result["support"], cabinConfig=result["cabin"])
    attrs = act.findall("content/applicCrossRefTable/productAttributeList/productAttribute")
    if (sorted(n.get("id") for n in attrs) != sorted(["SerialNo", *expected])
            or [n.get("id") for n in attrs if n.get("productIdentifier") == "primary"] != ["SerialNo"]):
        return False

    def properties(nodes, tag, field):
        values = {}
        for node in nodes:
            ident = node.attrib["applicPropertyIdent"]
            if node.tag != tag or node.get("applicPropertyType") != "prodattr" or ident in values:
                raise ValueError("unsupported or duplicate property")
            values[ident] = node.attrib[field]
        return values

    products = [properties(row, "assign", "applicPropertyValue")
                for row in pct.findall("content/productCrossRefTable/product")]
    row = _one(r for r in products if r["SerialNo"] == result["msn"])
    expr = _one(dm.findall(STATUS + "applic/evaluate"))
    return (row == dict(SerialNo=result["msn"], **expected) and expr.get("andOr") == "and"
            and properties(expr, "assert", "applicPropertyValues") == expected
            and dm.findtext(STATUS + "applic/displayText/simplePara") == " / ".join(expected.values()))


def _wording(dm, result):
    paragraphs = ["".join(el.itertext()) for el in dm.findall("content/description/levelledPara/para")]
    lines = [text for text in paragraphs if text.startswith("The support transfers")]
    result["sentence"] = lines[0] if len(lines) == 1 else None
    expected = ["The cooling pack has bracket {bracket} and support {support}.".format(**result),
                "The bracket has 5 diagonal ribs in five bays."]
    if result["nha_is_receiver"]:
        expected.append("The {nha} is the next higher assembly (NHA) of the support.".format(**result))
    expected.extend([result["expected_sentence"],
                     "The support connects the pack to the structure at interface {cabin}.".format(**result),
                     "This combination applies to the {series} configuration.".format(**result)])
    return paragraphs == expected


def project(msn, overrides=None):
    """Project one frozen draft. Override only named study files with in-memory bytes."""
    if type(msn) is not str or msn not in CASES:
        raise ValueError("Expected MSN 003 or 004")
    series, key, diff = CASES[msn]
    filename = f"DMC-AMPEL360-{diff}-21-50-0100-00A-040A-A_000-02_EN-US.XML"
    lock, manifest = _index("input_lock.json", LOCK), _index("output/manifest.json", MANIFEST)
    source_ids = ["baseline", "stack_" + key, "cabin_" + series, "disposition_" + series,
                  "catalog_" + series, "plm_" + series, "stress_" + series]
    files = {f"{k}.json": (f"sources/{k}.json", lock[f"sources/{k}.json"]) for k in source_ids}
    for name in (ACT, PCT, filename):
        path = "csdb/current/" + name
        files[name] = ("output/" + path, manifest[path])
    overrides = {} if overrides is None else overrides
    if not isinstance(overrides, dict) or set(overrides) - files.keys() or not all(
            isinstance(raw, bytes) for raw in overrides.values()):
        raise ValueError("Override keys must name inputs for this MSN and values must be bytes")
    result = dict(msn=msn, series=series, filename=filename, trace=[], findings=[],
                  bracket=None, support=None, cabin=None, nha=None, receiver=None, nha_is_receiver=None,
                  dmc=None, issue=None, language=None, qa=None, sentence=None, expected_sentence=None)
    inputs, mismatched = {}, set()
    for name, (path, pin) in files.items():
        try:
            raw = overrides[name] if name in overrides else (X21 / path).read_bytes()
        except OSError:
            raw = None
        actual = sha256(raw).hexdigest() if raw is not None else None
        if actual != pin:
            result["findings"].append("BYTES: " + name)
            mismatched.add(name)
        result["trace"].append(dict(path="../x21/" + path, sha256=actual, expected_sha256=pin,
                                    origin="override" if name in overrides else "file"))
        inputs[name] = raw
    result["sha256"] = result["trace"][-1]["sha256"]
    result["digest_ok"] = not mismatched.intersection((ACT, PCT, filename))

    def evidence():
        if any(k + ".json" in mismatched for k in source_ids):
            return False
        src = {k: json.loads(inputs[k + ".json"]) for k in source_ids}
        pins = src["disposition_" + series]["digest_set"]
        if any(pins[k] != lock["sources/" + k + ".json"] for k in source_ids if not k.startswith("disposition_")):
            return False
        result.update(_engineering(msn, series, key, src))
        return True

    def xml(name):
        try:
            data = inputs[name] or b""
            if b"<!DOCTYPE" not in data:
                return ET.fromstring(data.decode("utf-8"))
        except (ET.ParseError, UnicodeError):
            pass
        return ET.Element("invalid")

    act, pct, dm = map(xml, (ACT, PCT, filename))
    checks = {"evidence_ok": evidence, "identity_ok": lambda: _identities(act, pct, dm, filename, result),
              "applicability_ok": lambda: _applicable(act, pct, dm, result),
              "wording_ok": lambda: _wording(dm, result)}
    for flag, check in checks.items():
        try:
            result[flag] = check()
        except (KeyError, ValueError, TypeError):
            result[flag] = False
        if not result[flag]:
            result["findings"].append(flag.removesuffix("_ok").upper())
    result["valid"] = not result["findings"]
    return result
