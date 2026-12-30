[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 407 · G1

`AMPEL360/LAYOUT-407`

A dominated · B dominated · C rejected

### G1 layout

`1110100110` from R01 to R10. Ribs present · R01, R02, R03, R05, R08, R09. Mass **161.379 g**. Cost index **211.270**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.49063878 | 0.05936122 | 96.25121 | 0 | — |
| B | Dominated | 0.49063878 | 0.15936122 | 96.25121 | 0 | — |
| C | Rejected | 0.56423460 | -0.01423460 | 110.68889 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 46. Layout 921 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `754b19f519ae2f7f8b63b807f4faebfe0dce630d202fb4f2a74dc6844e61ab65`
- C · `403d751f6f982ddbe334fced288c59563774b565b5a434ecae5d0b4dc0a6ea56`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 921 · G1](LAYOUT-921.md) · `LAYOUT-921`
