[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 216 · G1

`AMPEL360/LAYOUT-216`

A rejected · B rejected · C rejected

### G1 layout

`0001101100` from R01 to R10. Ribs present · R04, R05, R07, R08. Mass **154.395 g**. Cost index **161.230**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.99798526 | -0.44798526 | 296.44236 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.99798526 | -0.34798526 | 296.44236 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.14768305 | -0.59768305 | 340.90871 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `226a5c39f78d2015e391fd3ae6fd0e07aafd224c3f914a15a5e828e6eb8e10c0`
- C · `cafd5441e2c66e9f8cfc88fee2c9a04d8f89f0f9afbb53da3bc4bb0e0304ab60`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
