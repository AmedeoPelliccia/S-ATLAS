[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 679 · G1

`AMPEL360/LAYOUT-679`

A dominated · B dominated · C rejected

### G1 layout

`1110010101` from R01 to R10. Ribs present · R01, R02, R03, R06, R08, R10. Mass **164.480 g**. Cost index **188.785**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.50599120 | 0.04400880 | 79.98144 | 0 | — |
| B | Dominated | 0.50599120 | 0.14400880 | 79.98144 | 0 | — |
| C | Rejected | 0.58188988 | -0.03188988 | 91.97866 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 37. Layout 922 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `f3054a655059201dc5f8aaf20f8d512ab6adcfb990add91c37c57536d3695ceb`
- C · `b4aa79c79fd8e67bcffbabd9facfe5545c8f43033ee76dbba312a785011f7f37`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 922 · G1](LAYOUT-922.md) · `LAYOUT-922`
