[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 436 · G1

`AMPEL360/LAYOUT-436`

A rejected · B rejected · C rejected

### G1 layout

`0010110110` from R01 to R10. Ribs present · R03, R05, R06, R08, R09. Mass **156.608 g**. Cost index **182.169**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.61417262 | -0.06417262 | 250.03948 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.61417262 | 0.03582738 | 250.03948 | 0 | nominal stress |
| C | Rejected | 0.70629851 | -0.15629851 | 287.54540 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `33eb7d5fb17c950139ed1cf5ea4f33021908ef55bb41f82b15783b369ce6a70d`
- C · `d8781663470a2f86d78a3cb9b26d87c4000a0050d1d6dadf245926108e8e7705`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
