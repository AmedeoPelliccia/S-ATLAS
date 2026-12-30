[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 697 · G1

`AMPEL360/LAYOUT-697`

A dominated · B dominated · C rejected

### G1 layout

`1001110101` from R01 to R10. Ribs present · R01, R04, R05, R06, R08, R10. Mass **163.550 g**. Cost index **186.680**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.48649849 | 0.06350151 | 88.84463 | 0 | — |
| B | Dominated | 0.48649849 | 0.16350151 | 88.84463 | 0 | — |
| C | Rejected | 0.55947326 | -0.00947326 | 102.17133 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 33. Layout 922 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `78104e8be5908a197115d12e194baad4b087241fa1646706cb900eaf9a78bed0`
- C · `c8aec66fcc5921abdc4a87652116fcd001f0aec7292046d2aa9de9b9f136ff77`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 922 · G1](LAYOUT-922.md) · `LAYOUT-922`
