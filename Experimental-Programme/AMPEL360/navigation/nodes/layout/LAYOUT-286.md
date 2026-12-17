[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 286 · G1

`AMPEL360/LAYOUT-286`

A rejected · B rejected · C rejected

### G1 layout

`0111100010` from R01 to R10. Ribs present · R02, R03, R04, R05, R09. Mass **158.931 g**. Cost index **185.178**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.90373617 | -0.35373617 | 237.96282 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.90373617 | -0.25373617 | 237.96282 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.03929660 | -0.48929660 | 273.65724 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `0be51276c024558f7eb2c3977cc902519f3839b05fbb40bb6b5de89610eb0aca`
- C · `9e2e4eea39b33b68231d072a1e615ae2e387d71aacbf5af130a0dff930bce139`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
