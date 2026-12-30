[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 481 · G1

`AMPEL360/LAYOUT-481`

A rejected · B rejected · C rejected

### G1 layout

`1000011110` from R01 to R10. Ribs present · R01, R06, R07, R08, R09. Mass **156.585 g**. Cost index **179.653**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.81368647 | -0.26368647 | 243.20785 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.81368647 | -0.16368647 | 243.20785 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.93573944 | -0.38573944 | 279.68903 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `377e42cb2f55b07d7a02ff8b57052b17dccec464769a06b159a6ecc205cb9007`
- C · `17076845b4024d732e6e06b99a258c1965672b476a442f8259af72d681b96a28`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
