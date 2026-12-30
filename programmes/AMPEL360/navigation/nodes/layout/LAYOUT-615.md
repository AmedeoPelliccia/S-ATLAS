[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 615 · G1

`AMPEL360/LAYOUT-615`

A dominated · B dominated · C rejected

### G1 layout

`1110011001` from R01 to R10. Ribs present · R01, R02, R03, R06, R07, R10. Mass **162.969 g**. Cost index **203.803**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.48982358 | 0.06017642 | 88.80400 | 0 | — |
| B | Dominated | 0.48982358 | 0.16017642 | 88.80400 | 0 | — |
| C | Rejected | 0.56329711 | -0.01329711 | 102.12460 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 51. Layout 921 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `fbe20e23f0eeeb2c4d6001fb7c587a7980086f072e30f422fe170fc1a81e47d7`
- C · `767f0322ee2a5e1507bcb41e2adcfd0dedbe5e6cb1edd885b1b9bdbd7eaba47c`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 921 · G1](LAYOUT-921.md) · `LAYOUT-921`
