[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 853 · G1

`AMPEL360/LAYOUT-853`

A dominated · B dominated · C rejected

### G1 layout

`1010101011` from R01 to R10. Ribs present · R01, R03, R05, R07, R09, R10. Mass **157.618 g**. Cost index **210.825**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.51246881 | 0.03753119 | 95.33266 | 0 | — |
| B | Dominated | 0.51246881 | 0.13753119 | 95.33266 | 0 | — |
| C | Rejected | 0.58933913 | -0.03933913 | 109.63256 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 10. Layout 421 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `cef8e89bd7bdb79853950c634aa7719f28a0d1a0b9ae921569e26d9c34fd6c47`
- C · `f944762e724648835578a9111c5045260ab37813d0c6703708ebfe4ecd794daf`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 421 · G1](LAYOUT-421.md) · `LAYOUT-421`
