[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 453 · G1

`AMPEL360/LAYOUT-453`

A rejected · B rejected · C rejected

### G1 layout

`1010001110` from R01 to R10. Ribs present · R01, R03, R07, R08, R09. Mass **155.368 g**. Cost index **192.363**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.82050929 | -0.27050929 | 247.47901 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.82050929 | -0.17050929 | 247.47901 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.94358568 | -0.39358568 | 284.60087 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `41deac4b320e383b3a0fb54dc4dfca102e241f47d7ab98461b07ad59e14d777a`
- C · `d4f7881fbe09810dfcd5c311d92aa6a3b0d0c1c7e91e9933b92ad4f08607d746`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
