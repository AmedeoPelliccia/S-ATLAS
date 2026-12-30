[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 667 · G1

`AMPEL360/LAYOUT-667`

A dominated · B dominated · C rejected

### G1 layout

`1101100101` from R01 to R10. Ribs present · R01, R02, R04, R05, R08, R10. Mass **164.626 g**. Cost index **189.380**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.49529333 | 0.05470667 | 80.92929 | 0 | — |
| B | Dominated | 0.49529333 | 0.15470667 | 80.92929 | 0 | — |
| C | Rejected | 0.56958733 | -0.01958733 | 93.06868 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 39. Layout 922 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `8fda5f9b669935df5706287f500d944e4a258310c74ad4c0b9476a503e764065`
- C · `8cc1f2c2eff7b25ab0cdce6b178bd41bc9f48ebeae23f695223001a9c9e6cf47`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 922 · G1](LAYOUT-922.md) · `LAYOUT-922`
