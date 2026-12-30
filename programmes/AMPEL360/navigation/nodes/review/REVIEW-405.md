[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../experiments/21-50-windows/derived/sweep.csv)

# 597 → 405 · Change in Pareto front membership

`AMPEL360/REVIEW-405`

Layout 597 is the only one that dominates 405 in A.

### Two closely spaced load factors

| λ | Feasible | On the front | Bracket 597 | Bracket 405 |
| --- | --- | --- | --- | --- |
| 1.002 | 107 | 19 | On the front | Off the front |
| 1.003 | 106 | 19 | Off the front | On the front |

Layout 597 exceeds the deflection limit. In the separate test D, the same replacement occurs when 597 is removed from the population without changing the loads.

### Interval for layout 405

**Pareto interval** · `(1.0022918594695118, 1.066711722452718]`. Number of layouts that dominate this candidate in A · 1. Layout 597 is the last to dominate the candidate. It remains feasible at the lower bound. The candidate joins the front only above that bound. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

This comparison illustrates when to reopen the analysis. It records no product decision.

## Outgoing relationships

- This node → reassesses → [Bracket 405 · G1](../layout/LAYOUT-405.md) · `LAYOUT-405`
- This node → compares → [Bracket 597 · G1](../layout/LAYOUT-597.md) · `LAYOUT-597`
- This node → refers to → [When to reconsider a bracket](../report/REPORT-WINDOWS.md) · `REPORT-WINDOWS`

## Incoming relationships

- [G1 · Cooling pack bracket](../family/FAMILY-G1.md) → illustrates → This node · `FAMILY-G1`
