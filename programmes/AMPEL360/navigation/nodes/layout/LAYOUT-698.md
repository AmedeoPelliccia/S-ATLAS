[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 698 · G1

`AMPEL360/LAYOUT-698`

A dominated · B dominated · C rejected

### G1 layout

`0101110101` from R01 to R10. Ribs present · R02, R04, R05, R06, R08, R10. Mass **165.436 g**. Cost index **168.407**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.49252261 | 0.05747739 | 90.61078 | 0 | — |
| B | Dominated | 0.49252261 | 0.15747739 | 90.61078 | 0 | — |
| C | Rejected | 0.56640101 | -0.01640101 | 104.20240 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 10. Layout 938 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `6aa2c15c00e86b5c35d7c5ef58140c50e3a92307320a3a31dc45c76ff80fb838`
- C · `c74137c59fe5ab92507058107312f2e35445002e6e39dfb21b69ffe4c5cf2a54`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 938 · G1](LAYOUT-938.md) · `LAYOUT-938`
