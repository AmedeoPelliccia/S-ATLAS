[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 601 · G1

`AMPEL360/LAYOUT-601`

A dominated · B dominated · C rejected

### G1 layout

`1001101001` from R01 to R10. Ribs present · R01, R04, R05, R07, R10. Mass **157.534 g**. Cost index **184.770**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.51925281 | 0.03074719 | 93.07071 | 0 | — |
| B | Dominated | 0.51925281 | 0.13074719 | 93.07071 | 0 | — |
| C | Rejected | 0.59714073 | -0.04714073 | 107.03132 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 2. Layout 421 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `62d7fbdeaea63af65922c2b26eaaf1e3495cc40dab6c96fcacca0e4c98dfc4e4`
- C · `5e33d1cec9dff111487fe08b7269ea2d35f49dc91e5a24686746a86e2d54f190`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 421 · G1](LAYOUT-421.md) · `LAYOUT-421`
