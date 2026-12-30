[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 890 · G1

`AMPEL360/LAYOUT-890`

A dominated · B dominated · C dominated

### G1 layout

`0101111011` from R01 to R10. Ribs present · R02, R04, R05, R06, R07, R09, R10. Mass **165.854 g**. Cost index **198.178**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.45340388 | 0.09659612 | 90.14549 | 0 | — |
| B | Dominated | 0.45340388 | 0.19659612 | 90.14549 | 0 | — |
| C | Dominated | 0.52141446 | 0.02858554 | 103.66731 | 0 | — |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 58. Layout 921 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `4fc4d1266ac5621c95553627d8693a1bc8fe37634d2fbbf824b98f76ce33bfaf`
- C · `365896bd9d7520fbcb8184bc69dcbc5317fb123fd25504ba59539961a305b286`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 921 · G1](LAYOUT-921.md) · `LAYOUT-921`
