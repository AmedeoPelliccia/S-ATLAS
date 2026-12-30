[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 347 · G1

`AMPEL360/LAYOUT-347`

A dominated · B dominated · C rejected

### G1 layout

`1101101010` from R01 to R10. Ribs present · R01, R02, R04, R05, R07, R09. Mass **161.713 g**. Cost index **204.987**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.51372559 | 0.03627441 | 102.85967 | 0 | — |
| B | Dominated | 0.51372559 | 0.13627441 | 102.85967 | 0 | — |
| C | Rejected | 0.59078442 | -0.04078442 | 118.28861 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 43. Layout 921 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `48480e78f4132da3280285db91da38fd29974d6e5177beb982b7c2d68856255b`
- C · `4ed3bd1bc1342faf1e82fe142125023a5ae571a0991089b46e574b700b2d6f8b`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 921 · G1](LAYOUT-921.md) · `LAYOUT-921`
