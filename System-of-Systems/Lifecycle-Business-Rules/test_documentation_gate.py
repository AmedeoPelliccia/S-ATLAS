"""Programme-independent L-BREX tests for the documentation profile."""
import unittest
from pathlib import Path
import engine07
import documentation_gate as gate


class Policy(unittest.TestCase):
    def setUp(self):
        self.profile = gate.profile()

    def test_gate_selection(self):
        self.assertEqual(set(self.profile.gates), {"FIRST_FLIGHT", "DELIVERY"})
        self.assertEqual(len(self.profile.rules), 11)
        # One review has one intended use. The gates have conflicting event constants.
        with self.assertRaises(engine07.Invalid):
            self.profile.evaluate(["FIRST_FLIGHT", "DELIVERY"], {})

    def test_pin(self):
        with self.assertRaises(engine07.Invalid):
            engine07.Profile(gate.POLICY.read_bytes() + b" ", gate.PIN)

    def test_no_evidence(self):
        for event in self.profile.gates:
            status, rules = self.profile.evaluate([event], {})
            self.assertEqual(status, "HOLD")
            self.assertTrue(all(r["missing"] and not r["failed"] for r in rules))

    def test_authorisation_request_blocked_even_if_evidence_missing(self):
        for event in self.profile.gates:
            status, rules = self.profile.evaluate([event], {"authorise_event": True})
            self.assertEqual(status, "BLOCK")
            self.assertTrue(rules[0]["missing"] and rules[0]["failed"])

    def test_schema(self):
        try:
            import jsonschema
        except ModuleNotFoundError:
            self.skipTest("Install jsonschema for structural validation")
        schema = Path(__file__).with_name("lbrex-0.7.schema.json")
        jsonschema.validate(engine07.parse(gate.POLICY.read_bytes()), engine07.parse(schema.read_bytes()))


if __name__ == "__main__":
    unittest.main()
