[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 619 · G1

`AMPEL360/LAYOUT-619`

A dominated · B dominated · C rejected

### G1 layout

`1101011001` from R01 to R10. Ribs present · R01, R02, R04, R06, R07, R10. Mass **164.814 g**. Cost index **187.502**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.49724736 | 0.05275264 | 90.24316 | 0 | — |
| B | Dominated | 0.49724736 | 0.15275264 | 90.24316 | 0 | — |
| C | Rejected | 0.57183446 | -0.02183446 | 103.77964 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 38. Layout 922 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `65205f65fbe1b7cf98f1178f1161372d329cf210bc2e66336bb9b1367ca0483a`
- C · `89cb29c806a2776165d7dcc50cd9e942f1949b956e52598d09975f218d8cea2c`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 922 · G1](LAYOUT-922.md) · `LAYOUT-922`
