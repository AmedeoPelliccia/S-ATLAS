[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 740 · G1

`AMPEL360/LAYOUT-740`

A rejected · B rejected · C rejected

### G1 layout

`0010011101` from R01 to R10. Ribs present · R03, R06, R07, R08, R10. Mass **157.580 g**. Cost index **170.800**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.61303771 | -0.06303771 | 249.96870 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.61303771 | 0.03696229 | 249.96870 | 1 | nominal stress, access |
| C | Rejected | 0.70499337 | -0.15499337 | 287.46400 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `1ad7e043fb26b2d2a059ee9dede68f7ca993b62717c1bd36e0eb4ce71e37f860`
- C · `f6dbbd6bfcb073ad62ae9e17455ca2f2dbb0e0b9a0b03d685859d95ba8daccf3`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
