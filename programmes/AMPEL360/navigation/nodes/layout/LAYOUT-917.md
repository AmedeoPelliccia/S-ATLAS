[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 917 · G1

`AMPEL360/LAYOUT-917`

A dominated · B dominated · C rejected

### G1 layout

`1010100111` from R01 to R10. Ribs present · R01, R03, R05, R08, R09, R10. Mass **159.129 g**. Cost index **203.307**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.48724696 | 0.06275304 | 95.01346 | 0 | — |
| B | Dominated | 0.48724696 | 0.16275304 | 95.01346 | 0 | — |
| C | Rejected | 0.56033400 | -0.01033400 | 109.26547 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 18. Layout 409 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `7e01b3a07e1d5809aad83558aa13291be5ee30adfef1e86899daca6b0364afce`
- C · `ff8b3bde83a75ffd2b862e08e4af296f0a59784574c5b4f392ea51a58038f2b7`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 409 · G1](LAYOUT-409.md) · `LAYOUT-409`
