[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 854 · G1

`AMPEL360/LAYOUT-854`

A dominated · B dominated · C rejected

### G1 layout

`0110101011` from R01 to R10. Ribs present · R02, R03, R05, R07, R09, R10. Mass **159.505 g**. Cost index **197.551**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.49735448 | 0.05264552 | 87.49376 | 0 | — |
| B | Dominated | 0.49735448 | 0.15264552 | 87.49376 | 0 | — |
| C | Rejected | 0.57195765 | -0.02195765 | 100.61782 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 23. Layout 409 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `ac7dd0bb3efc001f9752165712d33a851a9dd62d2a691c852a6dd2b3db1f4f7c`
- C · `a1841a7d2ae7c1b3876c1502fa2375b6340403af53f583edb05a3310a0dc5309`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 409 · G1](LAYOUT-409.md) · `LAYOUT-409`
