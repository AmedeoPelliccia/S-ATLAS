"""Verify the boundary to the unmodified WD07 parser and quantity predicates."""
from decimal import Decimal
import json
import sys
import unittest

from observations import HERE, build, fixed, project

sys.path.insert(0, str(HERE.parents[3] / "System-of-Systems" / "Lifecycle-Business-Rules"))
try:
    import engine07 as rules
finally:
    sys.path.pop(0)


class Projection(unittest.TestCase):
    def test_strict_reader_and_rule(self):
        with self.assertRaisesRegex(rules.Invalid, "unsupported number"):
            rules.parse((HERE / "results.json").read_bytes())
        self.assertEqual(build(), (HERE / "observations.json").read_bytes())
        report = rules.parse(build())
        for key, row in report["cases"].items():
            for rib, width in row["widths"].items():
                target = {"unit": "mm", "value": "2.70" if rib == key else "3.00"}
                self.assertTrue(rules.test(["within_band", "width", target, target], {"width": width}))
            self.assertEqual(row["volume_scope"], "SKILL_ONLY")
            for item in ("volume", "delta_volume"):
                with self.assertRaisesRegex(rules.Invalid, "unknown unit"):
                    rules.quantity(row[item])

    def test_episodes(self):
        recorded = rules.parse(build())["cases"]
        seen = []
        for line in (HERE / "examples.jsonl").read_bytes().splitlines():
            record = rules.parse(line)
            for msg in record["messages"]:
                if msg["role"] != "tool":
                    continue
                reply = rules.parse(msg["content"].encode())
                if reply["state"] == "PREVIEW_ONLY":
                    key = reply["rib"]
                    seen.append(key)
                    self.assertEqual(reply["source_sha256"], recorded["base"]["fcstd_sha256"])
                    for name in ("widths", "volume", "delta_volume", "volume_scope"):
                        self.assertEqual(reply[name], recorded[key][name])
                else:
                    self.assertFalse({"widths", "volume", "delta_volume"} & reply.keys())
        self.assertCountEqual(seen, ["A", "B"])

    def test_no_rounding_or_coercion(self):
        for value in (True, "2.70", Decimal("2.7001"), float("inf"), float("nan")):
            with self.subTest(value=value), self.assertRaises(ValueError):
                fixed(value, "mm")
        self.assertEqual(fixed(-0.0, "mm")["value"], "0.00")

    def test_substitution(self):
        data = json.loads((HERE / "results.json").read_bytes(), parse_float=Decimal)
        for row in (data["B"], {**data["A"], "delta_mm3": 0},
                    {**data["A"], "volume_mm3": Decimal("44702.101838")}):
            with self.assertRaises(ValueError):
                project(data["base"], row, "A")
