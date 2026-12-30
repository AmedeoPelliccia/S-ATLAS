[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 405 · G1

`AMPEL360/LAYOUT-405`

A dominated · B dominated · C rejected

### G1 layout

`1010100110` from R01 to R10. Ribs present · R01, R03, R05, R08, R09. Mass **155.798 g**. Cost index **194.142**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.51560322 | 0.03439678 | 96.21082 | 0 | — |
| B | Dominated | 0.51560322 | 0.13439678 | 96.21082 | 0 | — |
| C | Rejected | 0.59294370 | -0.04294370 | 110.64244 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `(1.0022918594695118, 1.066711722452718]`. Number of layouts that dominate this candidate in A · 1. Layout 597 is the last to dominate the candidate. It remains feasible at the lower bound. The candidate joins the front only above that bound. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `511d5a0c34e375c90e6ce5c238f134252084747579e502aea68072205033da71`
- C · `e7dfab4bd7ced74326abfbe16f0c53ef12d6d625872fe6f54db9876f08b85d4a`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 597 · G1](LAYOUT-597.md) · `LAYOUT-597`

## Incoming relationships

- [597 → 405 · Change in Pareto front membership](../review/REVIEW-405.md) → reassesses → This node · `REVIEW-405`
