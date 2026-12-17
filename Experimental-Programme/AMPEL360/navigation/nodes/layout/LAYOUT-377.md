[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 377 · G1

`AMPEL360/LAYOUT-377`

A dominated · B dominated · C rejected

### G1 layout

`1001111010` from R01 to R10. Ribs present · R01, R04, R05, R06, R07, R09. Mass **160.637 g**. Cost index **204.787**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.49057065 | 0.05942935 | 104.11919 | 0 | — |
| B | Dominated | 0.49057065 | 0.15942935 | 104.11919 | 0 | — |
| C | Rejected | 0.56415625 | -0.01415625 | 119.73707 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 29. Layout 869 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `df210f912d6bacacb2cd389d06930b0c8563a643b01a1a9cbb870661ca8655a3`
- C · `bb2bf4535f0a0a60f855d84149417b374759211d2a47227c9d8614f4526d814c`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 869 · G1](LAYOUT-869.md) · `LAYOUT-869`
