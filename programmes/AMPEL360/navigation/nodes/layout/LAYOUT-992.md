[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 992 · G1

`AMPEL360/LAYOUT-992`

A rejected · B rejected · C rejected

### G1 layout

`0000011111` from R01 to R10. Ribs present · R06, R07, R08, R09, R10. Mass **156.222 g**. Cost index **164.917**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.20644212 | -0.65644212 | 322.56287 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.20644212 | -0.55644212 | 322.56287 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.38740843 | -0.83740843 | 370.94730 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `904e30497fda8d805a33e7e997d78e416a9a65e9fce504d83845c42883038fee`
- C · `d8e356e1b97cdcf4aac5d9811ea4458638565f853d70949c43f8f67687af4186`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
