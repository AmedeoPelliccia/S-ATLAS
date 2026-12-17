[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 710 · G1

`AMPEL360/LAYOUT-710`

A rejected · B rejected · C rejected

### G1 layout

`0110001101` from R01 to R10. Ribs present · R02, R03, R07, R08, R10. Mass **158.657 g**. Cost index **171.000**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.81338573 | -0.26338573 | 245.42111 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.81338573 | -0.16338573 | 245.42111 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.93539358 | -0.38539358 | 282.23428 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `6484eebfc3c35fd4830514a24a6eadf386ba1bfbc4f0cbb563e51f7cba48bdd7`
- C · `109859f58a0e6f7fa313dbb55e8245f556d00992c8d502efbb16636a458022ae`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
