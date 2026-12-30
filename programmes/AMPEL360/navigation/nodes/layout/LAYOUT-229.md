[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 229 · G1

`AMPEL360/LAYOUT-229`

A rejected · B rejected · C rejected

### G1 layout

`1010011100` from R01 to R10. Ribs present · R01, R03, R06, R07, R08. Mass **157.944 g**. Cost index **189.536**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.87521127 | -0.32521127 | 296.22780 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.87521127 | -0.22521127 | 296.22780 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.00649296 | -0.45649296 | 340.66197 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `7cbedbecc33384fe37fdcedd286a6dfd7577940906a2413265ac1c03fe15a5ea`
- C · `c3cd4f70629be2f6353ad4473ccd151e921513435274771b0f25b22af05a4fa0`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
