[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 443 · G1

`AMPEL360/LAYOUT-443`

A dominated · B dominated · C dominated

### G1 layout

`1101110110` from R01 to R10. Ribs present · R01, R02, R04, R05, R06, R08, R09. Mass **167.729 g**. Cost index **211.897**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.45212219 | 0.09787781 | 98.41775 | 0 | — |
| B | Dominated | 0.45212219 | 0.19787781 | 98.41775 | 0 | — |
| C | Dominated | 0.51994051 | 0.03005949 | 113.18041 | 0 | — |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 84. Layout 953 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `2286f1deac9c106a58c6199f452ba5bd91480967cb820be6bafd71cc38b32119`
- C · `084f651d2ca007d1031c9f8d6bf06bc3f081aeeec7c606bb9659f42d0bf210dd`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 953 · G1](LAYOUT-953.md) · `LAYOUT-953`
