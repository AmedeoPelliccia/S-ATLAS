[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 629 · G1

`AMPEL360/LAYOUT-629`

A dominated · B dominated · C rejected

### G1 layout

`1010111001` from R01 to R10. Ribs present · R01, R03, R05, R06, R07, R10. Mass **160.194 g**. Cost index **210.499**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.49768243 | 0.05231757 | 95.62943 | 0 | — |
| B | Dominated | 0.49768243 | 0.15231757 | 95.62943 | 0 | — |
| C | Rejected | 0.57233480 | -0.02233480 | 109.97384 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 29. Layout 869 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `10eb302cabada10488ebeb4716f59a2067909ff160fb7c55f19d14ea5da2f9c7`
- C · `0ae80bd0fb07f6e29e64baf33cb89777edb2b1b08f1e5d4926d30c912820471b`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 869 · G1](LAYOUT-869.md) · `LAYOUT-869`
