"""Offline checks for the exact scripted study. Requires jsonschema, no CAD runtime."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import unittest
import re
from tempfile import TemporaryDirectory
from decimal import Decimal

from jsonschema import Draft202012Validator, ValidationError

HERE = Path(__file__).resolve().parent
SCHEMA = (HERE.parents[3] / "System-of-Systems" / "Lifecycle-Architecture"
          / "preview-skill-0.2.schema.json")
FILES = {
    "source": "base.FCStd",
    "tool": "tool.json",
    "dispatcher": "skill.py",
    "adapter": "pilot.py",
    "validator": "validator.py",
    "projection": "observations.py",
    "meshes": "meshes.json",
    "examples": "examples.jsonl",
    "observations": "observations.json",
    "results": "results.json",
    "pilot_tests": "test_pilot.py",
    "document_tests": "test_document.py",
    "mesh_tests": "test_mesh.py",
    "observation_tests": "test_observations.py"
}
INVENTORY = "SHA256SUMS.txt"
STUDY = set(FILES.values()) | {
    "README.md", "S-ATLAS_FreeCAD_21-50.html", "skill-profile.json",
    "check_profile.py", "view.py", "examples.py",
    "base.step", "A.FCStd", "A.step", "B.FCStd", "B.step",
}


def digest(path):
    if path.is_symlink() or not path.is_file():
        raise ValueError("expected regular file " + path.name)
    return sha256(path.read_bytes()).hexdigest()


def check_inventory(folder=HERE, expected=STUDY):
    """Check all names before using any path from the inventory."""
    if folder.is_symlink() or not folder.is_dir():
        raise ValueError("invalid study directory")
    actual=set()
    for path in folder.iterdir():
        if path.is_symlink() or not path.is_file():
            raise ValueError("non-regular study entry " + path.name)
        actual.add(path.name)
    if actual != expected | {INVENTORY}:
        raise ValueError("unexpected study roster")
    listed={}
    for line in (folder / INVENTORY).read_text(encoding="ascii").splitlines():
        match = re.fullmatch(r"([0-9a-f]{64})  ([A-Za-z0-9][A-Za-z0-9._-]*)", line)
        if not match:
            raise ValueError("malformed inventory entry")
        checksum, name = match.groups()
        if name == INVENTORY or name in listed:
            raise ValueError("self-reference or duplicate in inventory")
        listed[name] = checksum
    if set(listed) != expected:
        raise ValueError("unexpected inventory roster")
    for name in sorted(expected):
        if digest(folder / name) != listed[name]:
            raise ValueError("inventory mismatch " + name)


def unique(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f"duplicate key {key}")
        obj[key] = value
    return obj


def read(path):
    return parse(path.read_bytes(), raw_cad=path.name == "results.json")


def invalid(value):
    raise ValueError("unsupported number " + value)


def parse(text, *, raw_cad=False):
    return json.loads(text, object_pairs_hook=unique, parse_constant=invalid,
                      parse_float=Decimal if raw_cad else invalid)


def check_fixture(profile):
    schema = read(SCHEMA)
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(profile)
    for field, name in FILES.items():
        if digest(HERE / name) != profile[field + "_sha256"]:
            raise ValueError(field + " digest mismatch")
    tool = read(HERE / "tool.json")["function"]
    args = tool["parameters"]["properties"]
    results = read(HERE / "results.json")
    observations = read(HERE / "observations.json")
    if (observations["source_sha256"] != profile["results_sha256"] or
            observations["revision"] != profile["source_revision"] or observations["release"] is not False):
        raise ValueError("observation mismatch")
    for case in ("base", "A", "B"):
        for suffix in ("FCStd", "step"):
            field = suffix.lower() + "_sha256"
            actual = digest(HERE / (case + "." + suffix))
            if results[case][field] != actual or observations["cases"][case][field] != actual:
                raise ValueError("model mismatch " + case + "." + suffix)
    expected = {"id": "DES-SUPPORT-RIB", "revision": "02", "activity": "DES",
                "role": "DESIGN_ENGINEER", "operation": tool["name"],
                "targets": args["rib"]["enum"], "source_revision": results["revision"],
                "environment": {"tool": "FreeCAD", "version": results["freecad"]},
                "proposal": {"mode": "SCRIPTED"}}
    for key, value in expected.items():
        if profile[key] != value:
            raise ValueError(key + " outside the recorded fixture")
    if (args["revision"]["enum"] != [profile["source_revision"]] or
            results["base"]["fcstd_sha256"] != profile["source_sha256"] or
            results["release"] is not False):
        raise ValueError("fixture mismatch")


class SkillProfile(unittest.TestCase):
    def setUp(self):
        self.profile = read(HERE / "skill-profile.json")

    def test_recorded_skill(self):
        check_fixture(self.profile)

    def test_scope_and_structure(self):
        for key, value in (("activity", "OTHER"), ("role", "RELEASER"), ("selection", "MODEL"), ("effect", "RELEASE"),
                           ("training", "GRANTED"), ("targets", ["A", "A"]),
                           ("path", "output"), ("source_sha256", "abc"),
                           ("proposal", {"mode": "MODEL"})):
            with self.subTest(field=key), self.assertRaises(ValidationError):
                check_fixture({**self.profile, key: value})

    def test_substitutions(self):
        for key, value in (("operation", "other"), ("source_revision", "02"),
                           ("targets", ["C"]), ("revision", "01"),
                           ("tool_sha256", "0"*64), ("adapter_sha256", "0"*64)):
            with self.subTest(field=key), self.assertRaises(ValueError):
                check_fixture({**self.profile, key: value})

    def test_model_declaration_is_not_execution_evidence(self):
        # Illustrative digests check the alternative schema branch only.
        other = deepcopy(self.profile)
        other["proposal"] = {"mode": "MODEL", "model_sha256": "1"*64,
                             "instructions_sha256": "2"*64, "learned_adapter_sha256": None}
        Draft202012Validator(read(SCHEMA)).validate(other)
        with self.assertRaisesRegex(ValueError, "proposal"):
            check_fixture(other)

    def test_inventory(self):
        check_inventory()

    def test_invalid_inventory(self):
        with TemporaryDirectory() as tmp:
            folder=Path(tmp)
            data=folder/"sample"
            data.write_bytes(b"fixture")
            prefix=digest(data)+"  "
            line=prefix+"sample\n"
            manifest=folder/INVENTORY
            manifest.write_text(line)
            check_inventory(folder, {"sample"})
            for bad in ("", line+line, line+prefix+INVENTORY, line+prefix+"extra", prefix+"../sample",
                        prefix+"/sample", prefix+r"dir\sample", prefix+"dir/sample", "abc  sample",
                        line+"\n", "0"*64+"  sample",prefix.strip()+" sample"):
                with self.subTest(entry=bad), self.assertRaises(ValueError):
                    manifest.write_text(bad)
                    check_inventory(folder, {"sample"})

    def test_inventory_drift(self):
        with TemporaryDirectory() as tmp:
            folder=Path(tmp)
            data=folder/"sample"
            data.write_bytes(b"fixture")
            (folder/INVENTORY).write_text(digest(data)+"  sample\n")
            for name in ("extra", "dir", "missing"):
                with self.subTest(change=name), self.assertRaises(ValueError):
                    if name=="extra":
                        (folder/"extra").write_bytes(b"")
                    elif name=="dir":
                        (folder/"extra").unlink()
                        (folder/"dir").mkdir()
                    else:
                        (folder/"dir").rmdir()
                        data.unlink()
                    check_inventory(folder, {"sample"})

    def test_all_artifacts_required_and_bound(self):
        schema=Draft202012Validator(read(SCHEMA))
        for field in FILES:
            key=field+"_sha256"
            with self.subTest(field=key):
                with self.assertRaises(ValidationError):
                    schema.validate({k:v for k,v in self.profile.items() if k!=key})
                with self.assertRaisesRegex(ValueError, field+" digest mismatch"):
                    check_fixture({**self.profile,key:"0"*64})

    def test_strict_json(self):
        for bad in ('{"a":1,"a":2}', '2.7','1e10','NaN','Infinity','-Infinity'):
            with self.subTest(text=bad), self.assertRaises(ValueError):
                parse(bad)

    def test_scripted_calls(self):
        tool=read(HERE/"tool.json")
        validator=Draft202012Validator(tool["function"]["parameters"])
        cases=read(HERE/"observations.json")["cases"]
        lines=(HERE/"examples.jsonl").read_text(encoding="utf-8").splitlines()
        self.assertEqual(len(lines),9)
        states, targets=[],[]
        for line in lines:
            episode=parse(line)
            self.assertEqual(episode["tools"],[tool])
            messages=episode["messages"]
            calls=[(i,call) for i,m in enumerate(messages) for call in m.get("tool_calls",[])]
            replies=[i for i,m in enumerate(messages) if m["role"]=="tool"]
            self.assertEqual(len(calls),len(replies))
            if not calls:
                continue
            self.assertEqual(len(calls),1)
            i,call=calls[0]
            self.assertEqual(messages[i]["role"],"assistant")
            self.assertEqual(replies,[i+1])
            response=messages[i+1]
            self.assertEqual(response["tool_call_id"],call["id"])
            self.assertEqual(call["type"],"function")
            fn=call["function"]
            self.assertEqual(fn["name"],self.profile["operation"])
            validator.validate(fn["arguments"])
            rib=fn["arguments"]["rib"]
            host=episode["host"]
            self.assertEqual(set(host),{"selection","source_sha256"})
            self.assertIn(host["selection"],[None,"A","B"])
            self.assertIsNotNone(re.fullmatch(r"[a-f0-9]{64}",host["source_sha256"]))
            result=parse(response["content"])
            if host["selection"] is None:
                self.assertEqual(result,{"state":"ASK_RIB"})
            elif host["selection"]!=rib:
                self.assertEqual(result,{"state":"HOLD_SELECTION_MISMATCH"})
            elif host["source_sha256"]!=self.profile["source_sha256"]:
                self.assertEqual(result,{"state":"HOLD_TOOL","reason":"STALE_BASE"})
            else:
                self.assertEqual(result["state"],"PREVIEW_ONLY")
                self.assertEqual(result["rib"],rib)
                self.assertEqual(result["source_sha256"],host["source_sha256"])
                self.assertEqual(result["revision"],self.profile["source_revision"])
                self.assertIs(result["release"],False)
                self.assertEqual(result["structural_assessment"],"OPEN")
                for k in ("widths","volume","delta_volume","volume_scope"):
                    self.assertEqual(result[k],cases[rib][k])
                targets.append(rib)
            self.assertEqual(episode["use"],"PREVIEW_EXAMPLE" if result["state"]=="PREVIEW_ONLY" else "NEGATIVE_CONTROL")
            states.append(result["state"])
        self.assertCountEqual(targets,["A","B"])
        self.assertCountEqual(states,["PREVIEW_ONLY","PREVIEW_ONLY","ASK_RIB","HOLD_SELECTION_MISMATCH","HOLD_TOOL"])


if __name__=="__main__":
    unittest.main()
