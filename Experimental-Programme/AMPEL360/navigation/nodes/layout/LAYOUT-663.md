[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 663 · G1

`AMPEL360/LAYOUT-663`

A dominated · B dominated · C rejected

### G1 layout

`1110100101` from R01 to R10. Ribs present · R01, R02, R03, R05, R08, R10. Mass **162.781 g**. Cost index **200.681**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.51206982 | 0.03793018 | 80.44378 | 0 | — |
| B | Dominated | 0.51206982 | 0.13793018 | 80.44378 | 0 | — |
| C | Rejected | 0.58888029 | -0.03888029 | 92.51034 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 46. Layout 921 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `834e1f9b1b18920dad35c07d1b0f47fe5f607db1f98348c5b71b94aced8fcdf6`
- C · `960c83f9377d83d58f04ab2cf5c5408d69be6d921402194a4ccd175a2a3155a2`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 921 · G1](LAYOUT-921.md) · `LAYOUT-921`
