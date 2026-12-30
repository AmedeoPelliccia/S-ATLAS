[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 230 · G1

`AMPEL360/LAYOUT-230`

A rejected · B rejected · C rejected

### G1 layout

`0110011100` from R01 to R10. Ribs present · R02, R03, R06, R07, R08. Mass **159.830 g**. Cost index **176.263**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.86063163 | -0.31063163 | 296.20779 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.86063163 | -0.21063163 | 296.20779 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.98972637 | -0.43972637 | 340.63896 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `e5b6569c4af939a44e5b4facc11cd6755739a791fc5a4756cba86e9e477d9dd6`
- C · `e1d9a59213b341c1ddc23b97a32fade4ec557d71d01f0cfaf8d998decc342a4f`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
