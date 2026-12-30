[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 168 · G1

`AMPEL360/LAYOUT-168`

A rejected · B rejected · C rejected

### G1 layout

`0001010100` from R01 to R10. Ribs present · R04, R06, R08. Mass **153.719 g**. Cost index **123.790**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.08174084 | -0.53174084 | 306.25917 | 0 | tip deflection, nominal stress |
| B | Rejected | 1.08174084 | -0.43174084 | 306.25917 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.24400197 | -0.69400197 | 352.19804 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `3cf0964d5f5a0dc74d014807683b94a0694f570ecc01e69d55dd42f0e38487db`
- C · `40881fb9e56197c5470e1c1bd684d747ae97d5183e129c9655fc25fb4aa70d69`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
