[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 437 · G1

`AMPEL360/LAYOUT-437`

A dominated · B dominated · C rejected

### G1 layout

`1010110110` from R01 to R10. Ribs present · R01, R03, R05, R06, R08, R09. Mass **160.303 g**. Cost index **208.570**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.48154637 | 0.06845363 | 98.88331 | 0 | — |
| B | Dominated | 0.48154637 | 0.16845363 | 98.88331 | 0 | — |
| C | Rejected | 0.55377832 | -0.00377832 | 113.71581 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 29. Layout 869 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `c1595ea1ed2fdee4816d0d2df9c58867af77f07961dc8dcd2f705023ffeef922`
- C · `608dfa78bd9b73b8a693dd96c6fba03ab6852ac7b2eb1e807dc7ee8c597e3ace`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 869 · G1](LAYOUT-869.md) · `LAYOUT-869`
