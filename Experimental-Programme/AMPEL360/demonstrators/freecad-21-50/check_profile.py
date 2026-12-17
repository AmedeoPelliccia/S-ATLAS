"""Offline checks for the exact scripted study. Requires jsonschema, no CAD runtime."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import unittest

from jsonschema import Draft202012Validator, ValidationError

HERE = Path(__file__).resolve().parent
SCHEMA = (HERE.parents[3] / "System-of-Systems" / "Lifecycle-Architecture"
          / "preview-skill-0.1.schema.json")
FILES = {"source": "base.FCStd", "tool": "tool.json", "adapter": "skill.py",
         "validator": "pilot.py", "tests": "test_pilot.py"}


def unique(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f"duplicate key {key}")
        obj[key] = value
    return obj


def read(path):
    return json.loads(path.read_bytes(), object_pairs_hook=unique)


def check_fixture(profile):
    schema = read(SCHEMA)
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(profile)
    for field, name in FILES.items():
        if sha256((HERE / name).read_bytes()).hexdigest() != profile[field + "_sha256"]:
            raise ValueError(field + " digest mismatch")
    tool = read(HERE / "tool.json")["function"]
    args = tool["parameters"]["properties"]
    results = read(HERE / "results.json")
    expected = {"id": "DES-SUPPORT-RIB", "revision": "01", "activity": "DES",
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
        for key, value in (("selection", "MODEL"), ("effect", "RELEASE"),
                           ("training", "GRANTED"), ("targets", ["A", "A"]),
                           ("path", "output"), ("source_sha256", "abc"),
                           ("proposal", {"mode": "MODEL"})):
            with self.subTest(field=key), self.assertRaises(ValidationError):
                check_fixture({**self.profile, key: value})

    def test_substitutions(self):
        for key, value in (("operation", "other"), ("source_revision", "02"),
                           ("targets", ["C"]), ("role", "RELEASER"),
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

    def test_scripted_calls(self):
        tool = read(HERE / "tool.json")
        validator = Draft202012Validator(tool["function"]["parameters"])
        lines = (HERE / "examples.jsonl").read_text(encoding="utf-8").splitlines()
        self.assertEqual(len(lines), 6)
        targets = []
        for line in lines:
            episode = json.loads(line, object_pairs_hook=unique)
            self.assertEqual(episode["tools"], [tool])
            for message in episode["messages"]:
                for call in message.get("tool_calls", []):
                    fn = call["function"]
                    self.assertEqual(fn["name"], self.profile["operation"])
                    validator.validate(fn["arguments"])
                    targets.append(fn["arguments"]["rib"])
        self.assertCountEqual(targets, self.profile["targets"])


if __name__ == "__main__":
    unittest.main()
