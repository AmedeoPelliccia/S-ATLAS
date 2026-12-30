[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 427 · G1

`AMPEL360/LAYOUT-427`

A dominated · B dominated · C rejected

### G1 layout

`1101010110` from R01 to R10. Ribs present · R01, R02, R04, R06, R08, R09. Mass **164.923 g**. Cost index **183.073**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.49194360 | 0.05805640 | 98.77363 | 0 | — |
| B | Dominated | 0.49194360 | 0.15805640 | 98.77363 | 0 | — |
| C | Rejected | 0.56573514 | -0.01573514 | 113.58968 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 29. Layout 922 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `6c785e2f87cdd6433e044b5a11fb90402ee1c03c64a942bed8c923af05c3edf7`
- C · `92b8151574874076976762b43a99e0c464913ce0802f831734fa146fccc29491`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 922 · G1](LAYOUT-922.md) · `LAYOUT-922`
