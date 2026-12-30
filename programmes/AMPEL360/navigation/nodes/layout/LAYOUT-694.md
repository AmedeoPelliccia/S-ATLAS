[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 694 · G1

`AMPEL360/LAYOUT-694`

A dominated · B dominated · C rejected

### G1 layout

`0110110101` from R01 to R10. Ribs present · R02, R03, R05, R06, R08, R10. Mass **163.591 g**. Cost index **184.707**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.48798353 | 0.06201647 | 85.56787 | 0 | — |
| B | Dominated | 0.48798353 | 0.16201647 | 85.56787 | 0 | — |
| C | Rejected | 0.56118106 | -0.01118106 | 98.40305 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 28. Layout 922 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `5e32672eda0a6b2d05cce6df458ff12c874a2f5c62d74e4c89b2bfe2f134dba9`
- C · `d7bcb703d4bfbc656a4ed7c79c586bad42c3c8441543702ec1f71a91e2d267ed`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 922 · G1](LAYOUT-922.md) · `LAYOUT-922`
