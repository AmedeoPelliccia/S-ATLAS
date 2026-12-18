"""Synthetic WD08 documentation checks. Run with python -B test_documentation.py -v.

The host supplies the current approved plan independently of the records under
review. Integer ticks share one clock. Observations refer to current issues and
recipient access, after source authentication. No result authorises an event.
"""
import unittest
from typing import NamedTuple


class Scope(NamedTuple):
    event: str
    event_id: str
    aircraft: str
    configuration: str
    requirements_revision: str
    recipient: str


class Plan(NamedTuple):
    scope: Scope
    issues: tuple[tuple[str, str], ...]
    effective_at: int
    event_at: int


class Record(NamedTuple):
    scope: Scope
    document: str
    issue: str
    status: str
    observed_at: int
    applicable: bool
    retrievable: bool
    comparison: tuple[str, str] | None = None


def assess(plan, records, checked_at):
    """Compare one event's evidence against its approved, effectivity-resolved list."""
    scope = plan.scope
    required = dict(plan.issues)
    if not all(type(x) is str and x.strip() for x in scope):
        return "HOLD"
    if len(required) != len(plan.issues) or not all(
            type(x) is str and x.strip() for pair in plan.issues for x in pair):
        return "HOLD"
    if set(required) != {r.document for r in records} or len(records) != len(required):
        return "HOLD"
    if scope.event == "FIRST_FLIGHT":
        if not {"Configuration Zero", "Differences", "Flight instructions",
                "Ground maintenance"} <= required.keys():
            return "HOLD"
        delta = next(r for r in records if r.document == "Differences")
        if delta.comparison != (required["Configuration Zero"], scope.configuration):
            return "HOLD"
        status = "CONTROLLED"
    elif scope.event == "DELIVERY" and required:
        status = "RELEASED"
    else:
        return "HOLD"
    if not all(type(t) is int for t in (plan.effective_at, checked_at, plan.event_at)):
        return "HOLD"
    for r in records:
        if (r.scope != scope or r.issue != required[r.document] or r.status != status
                or r.applicable is not True or r.retrievable is not True
                or type(r.observed_at) is not int
                or not plan.effective_at <= r.observed_at <= checked_at < plan.event_at):
            return "HOLD"
    return "DOCUMENTED"


# The two lists are illustrative. A programme owns the complete list for each aircraft.
FLIGHT = Plan(Scope("FIRST_FLIGHT", "F1", "T1", "TEST-B", "R1", "Test team"),
              (("Configuration Zero", "BASE-A"), ("Differences", "02"),
               ("Flight instructions", "04"), ("Ground maintenance", "03")), 10, 30)
DELIVERY = Plan(Scope("DELIVERY", "D1", "S1", "BUILD-A", "R3", "Customer A"),
                (("Aircraft record", "01"), ("Maintenance", "07"), ("Operations", "02")), 40, 60)

F = Scope("FIRST_FLIGHT", "F1", "T1", "TEST-B", "R1", "Test team")
TEST_SET = (
    Record(F, "Configuration Zero", "BASE-A", "CONTROLLED", 12, True, True),
    Record(F, "Differences", "02", "CONTROLLED", 16, True, True, ("BASE-A", "TEST-B")),
    Record(F, "Flight instructions", "04", "CONTROLLED", 19, True, True),
    Record(F, "Ground maintenance", "03", "CONTROLLED", 19, True, True),
)
D = Scope("DELIVERY", "D1", "S1", "BUILD-A", "R3", "Customer A")
HANDOVER = (
    Record(D, "Aircraft record", "01", "RELEASED", 42, True, True),
    Record(D, "Maintenance", "07", "RELEASED", 44, True, True),
    Record(D, "Operations", "02", "RELEASED", 46, True, True),
)


class Documentation(unittest.TestCase):
    def test_before_first_flight(self):
        self.assertEqual(assess(FLIGHT, TEST_SET, 20), "DOCUMENTED")
        for i in range(len(TEST_SET)):
            self.assertEqual(assess(FLIGHT, TEST_SET[:i] + TEST_SET[i+1:], 20), "HOLD")

    def test_wrong_comparison(self):
        zero, delta, *instructions = TEST_SET
        for pair in (None, ("OTHER", "TEST-B"), ("BASE-A", "OTHER")):
            row = delta._replace(comparison=pair)
            self.assertEqual(assess(FLIGHT, (zero, row, *instructions), 20), "HOLD")

    def test_draft_ground_task_and_incomplete_plan(self):
        draft = TEST_SET[-1]._replace(status="DRAFT")
        self.assertEqual(assess(FLIGHT, (*TEST_SET[:-1], draft), 20), "HOLD")
        reduced = FLIGHT._replace(issues=FLIGHT.issues[:-1])
        self.assertEqual(assess(reduced, TEST_SET[:-1], 20), "HOLD")

    def test_same_configuration_still_needs_comparison(self):
        same = F._replace(configuration="BASE-A")
        rows = [r._replace(scope=same) for r in TEST_SET]
        plan = FLIGHT._replace(scope=same)
        self.assertEqual(assess(plan, rows, 20), "HOLD")
        rows[1] = rows[1]._replace(comparison=("BASE-A", "BASE-A"))
        self.assertEqual(assess(plan, rows, 20), "DOCUMENTED")

    def test_full_delivery_set(self):
        self.assertEqual(assess(DELIVERY, HANDOVER, 50), "DOCUMENTED")
        self.assertEqual(assess(DELIVERY, HANDOVER[:-1], 50), "HOLD")
        self.assertEqual(assess(DELIVERY, HANDOVER + HANDOVER[:1], 50), "HOLD")
        self.assertEqual(assess(DELIVERY._replace(issues=()), (), 50), "HOLD")

    def test_issue_status_and_access(self):
        for change in (dict(issue="00"), dict(status="DRAFT"), dict(status="INTAKE"),
                       dict(retrievable=False), dict(applicable=False), dict(observed_at=39)):
            self.assertEqual(assess(DELIVERY, (HANDOVER[0]._replace(**change), *HANDOVER[1:]), 50), "HOLD")

    def test_event_and_recipient_scope(self):
        for field in Scope._fields:
            other = D._replace(**{field: "OTHER"})
            self.assertEqual(assess(DELIVERY, (HANDOVER[0]._replace(scope=other), *HANDOVER[1:]), 50), "HOLD")
        self.assertEqual(assess(DELIVERY, TEST_SET, 50), "HOLD")
        self.assertEqual(assess(FLIGHT, HANDOVER, 20), "HOLD")

    def test_strictly_before_event(self):
        for plan, rows in ((FLIGHT, TEST_SET), (DELIVERY, HANDOVER)):
            for tick in (plan.event_at, plan.event_at + 1):
                late = (rows[0]._replace(observed_at=tick), *rows[1:])
                self.assertEqual(assess(plan, late, plan.event_at - 1), "HOLD")
                self.assertEqual(assess(plan, rows, tick), "HOLD")

    def test_late_change_retry_and_unaffected_aircraft(self):
        other = D._replace(event_id="D2", aircraft="S2", recipient="Customer B")
        second = DELIVERY._replace(scope=other)
        unaffected = tuple(r._replace(scope=other) for r in HANDOVER)
        new = D._replace(configuration="BUILD-B", requirements_revision="R4")
        updated = DELIVERY._replace(scope=new, effective_at=52,
                                    issues=(("Aircraft record", "02"), ("Maintenance", "08"),
                                            ("Operations", "02")))
        self.assertEqual(assess(updated, HANDOVER, 50), "HOLD")
        refreshed = tuple(r._replace(scope=new, observed_at=54) for r in HANDOVER)
        self.assertEqual(assess(updated, refreshed, 55), "HOLD")
        retry = (refreshed[0]._replace(issue="02"), refreshed[1]._replace(issue="08"), refreshed[2])
        self.assertEqual(assess(updated, retry, 55), "DOCUMENTED")
        self.assertEqual(assess(second, unaffected, 55), "DOCUMENTED")


if __name__ == "__main__":
    unittest.main()
