[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 603 · G1

`AMPEL360/LAYOUT-603`

A dominated · B dominated · C rejected

### G1 layout

`1101101001` from R01 to R10. Ribs present · R01, R02, R04, R05, R07, R10. Mass **163.115 g**. Cost index **199.398**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.50657283 | 0.04342717 | 92.85398 | 0 | — |
| B | Dominated | 0.50657283 | 0.14342717 | 92.85398 | 0 | — |
| C | Rejected | 0.58255876 | -0.03255876 | 106.78208 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 49. Layout 921 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `cf4086bf423b6477e4967cd8997164a9234cc9c816eef4edc1b6f08901ba5314`
- C · `1bf1724a4305afa15d37edbb3ac8a70dc1e0b200219bdfe1ab4fa79f4015e5dd`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 921 · G1](LAYOUT-921.md) · `LAYOUT-921`
