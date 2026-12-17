[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 247 · G1

`AMPEL360/LAYOUT-247`

A rejected · B rejected · C rejected

### G1 layout

`1110111100` from R01 to R10. Ribs present · R01, R02, R03, R05, R06, R07, R08. Mass **166.330 g**. Cost index **232.987**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.83351022 | -0.28351022 | 296.98303 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.83351022 | -0.18351022 | 296.98303 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.95853676 | -0.40853676 | 341.53048 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `2537b427a7753300fc8ecbe7aa1266e185056f0fc4a930f379387afc7f8f15a7`
- C · `aad5875346799b902ec1e69747bf8942252fce2d197004e621e67ed683f9a7c0`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
