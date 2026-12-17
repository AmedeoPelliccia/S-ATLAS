[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 364 · G1

`AMPEL360/LAYOUT-364`

A rejected · B rejected · C rejected

### G1 layout

`0011011010` from R01 to R10. Ribs present · R03, R04, R06, R07, R09. Mass **157.425 g**. Cost index **179.199**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.61021271 | -0.06021271 | 236.14216 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.61021271 | 0.03978729 | 236.14216 | 1 | nominal stress, access |
| C | Rejected | 0.70174461 | -0.15174461 | 271.56349 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `6701d6acf4ebcc23054133bf1bedae4e3e43c83317f33bc9c13450cd783eca87`
- C · `f9c94a3779936b22ba799d3a6396748f1bfbe44df769386d0816622f1be3d996`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
