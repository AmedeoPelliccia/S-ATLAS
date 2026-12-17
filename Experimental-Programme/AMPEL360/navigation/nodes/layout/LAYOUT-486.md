[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 486 · G1

`AMPEL360/LAYOUT-486`

A rejected · B rejected · C rejected

### G1 layout

`0110011110` from R01 to R10. Ribs present · R02, R03, R06, R07, R08, R09. Mass **161.760 g**. Cost index **192.017**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.46140263 | 0.08859737 | 95.14151 | 1 | access |
| B | Rejected | 0.46140263 | 0.18859737 | 95.14151 | 1 | access |
| C | Rejected | 0.53061302 | 0.01938698 | 109.41274 | 1 | access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `40de3f4acbfa359b01d7767e0e58f325727a95f7d02c9c293cf2fc2103d31193`
- C · `01f1a23028a36af0ad4b518b07b1edbdaf16f6a7980da20a8a0f17dd5347f765`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
