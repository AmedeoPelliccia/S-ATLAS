[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../experiments/21-50-windows/derived/sweep.csv)

# 933 → 921 · Change in Pareto front membership

`AMPEL360/REVIEW-921`

In A, 29 layouts dominate 921. Layout 933 is the last of these to leave.

### Two closely spaced load factors

| λ | Feasible | On the front | Bracket 933 | Bracket 921 |
| --- | --- | --- | --- | --- |
| 1.146 | 40 | 5 | On the front | Off the front |
| 1.147 | 39 | 5 | Off the front | On the front |

A search restricted to a Hamming distance of two or less from the front in A misses layout 921. The full comparison recovers it when layout 933 leaves the front.

### Interval for layout 921

**Pareto interval** · `(1.1464004915395756, 1.15]`. Number of layouts that dominate this candidate in A · 29. Layout 933 is the last to dominate the candidate. It remains feasible at the lower bound. The candidate joins the front only above that bound. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

This comparison illustrates when to reopen the analysis. It records no product decision.

## Outgoing relationships

- This node → reassesses → [Bracket 921 · G1](../layout/LAYOUT-921.md) · `LAYOUT-921`
- This node → compares → [Bracket 933 · G1](../layout/LAYOUT-933.md) · `LAYOUT-933`
- This node → refers to → [When to reconsider a bracket](../report/REPORT-WINDOWS.md) · `REPORT-WINDOWS`

## Incoming relationships

- [G1 · Cooling pack bracket](../family/FAMILY-G1.md) → illustrates → This node · `FAMILY-G1`
- [When to reconsider a bracket](../report/REPORT-WINDOWS.md) → documents → This node · `REPORT-WINDOWS`
