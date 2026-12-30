[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 939 · G1

`AMPEL360/LAYOUT-939`

A dominated · B dominated · C dominated

### G1 layout

`1101010111` from R01 to R10. Ribs present · R01, R02, R04, R06, R08, R09, R10. Mass **168.255 g**. Cost index **192.239**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.46312127 | 0.08687873 | 70.82895 | 0 | — |
| B | Dominated | 0.46312127 | 0.18687873 | 70.82895 | 0 | — |
| C | Dominated | 0.53258946 | 0.01741054 | 81.45329 | 0 | — |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 50. Layout 954 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `d807e73f4f0f72572ab097bd36703ffae35e139b676999a8e01e30e351859aae`
- C · `96f8a254b993338fcc20054ad61f296546d0038e167402c99c7c00d0ab695582`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 954 · G1](LAYOUT-954.md) · `LAYOUT-954`
