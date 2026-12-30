[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 633 · G1

`AMPEL360/LAYOUT-633`

A dominated · B dominated · C rejected

### G1 layout

`1001111001` from R01 to R10. Ribs present · R01, R04, R05, R06, R07, R10. Mass **162.038 g**. Cost index **199.198**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.48403066 | 0.06596934 | 88.36203 | 0 | — |
| B | Dominated | 0.48403066 | 0.16596934 | 88.36203 | 0 | — |
| C | Rejected | 0.55663526 | -0.00663526 | 101.61633 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 38. Layout 921 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `5a3750cb7950f23d9610d6e2c47a2c2bb9d79db8e86e20dc93d47fabb8e613d2`
- C · `2d0c3ca2ebeb369692031c6d6a42f92c82fedf8a334fc8904da314b3e2c1428d`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 921 · G1](LAYOUT-921.md) · `LAYOUT-921`
