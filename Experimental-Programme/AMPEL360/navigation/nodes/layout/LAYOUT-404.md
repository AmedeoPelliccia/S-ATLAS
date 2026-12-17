[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 404 · G1

`AMPEL360/LAYOUT-404`

A rejected · B rejected · C rejected

### G1 layout

`0010100110` from R01 to R10. Ribs present · R03, R05, R08, R09. Mass **152.104 g**. Cost index **167.741**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.64693672 | -0.09693672 | 249.14727 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.64693672 | 0.00306328 | 249.14727 | 0 | nominal stress |
| C | Rejected | 0.74397723 | -0.19397723 | 286.51936 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `b626afd1391a19e0590dbea57b04cd7dc061948329362e390f2b964872896c06`
- C · `fb47e7ee34c38f7a51aefc545541eecc51ce47763a6b97de4c6f4ae4de9a3f94`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
