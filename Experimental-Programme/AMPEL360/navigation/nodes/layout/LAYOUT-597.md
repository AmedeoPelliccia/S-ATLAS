[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 597 · G1

`AMPEL360/LAYOUT-597`

A on the front · B on the front · C rejected

### G1 layout

`1010101001` from R01 to R10. Ribs present · R01, R03, R05, R07, R10. Mass **155.689 g**. Cost index **193.571**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | On the front | 0.54874236 | 0.00125764 | 95.40347 | 0 | — |
| B | On the front | 0.54874236 | 0.10125764 | 95.40347 | 0 | — |
| C | Rejected | 0.63105371 | -0.08105371 | 109.71399 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `[1, 1.0022918594695118]`. Number of layouts that dominate this candidate in A · 0. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `45359da55a03c28422b8b9685fe5eefafeae3e6d8834525ddf3009c50d8030bf`
- C · `0b2a8302f4b452f3a40f0288f2af76beddf200951dd4567de3af7944ff5adb53`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`

## Incoming relationships

- [X21 contract · 0.2.0](../doc/X21.md) → compares → This node · `X21`
- [Scenario A · Reference](../scenario/SCENARIO-A.md) → includes on the front → This node · `SCENARIO-A`
- [Scenario B · Higher deflection limit](../scenario/SCENARIO-B.md) → includes on the front → This node · `SCENARIO-B`
- [Bracket 405 · G1](LAYOUT-405.md) → has as its last dominating layout → This node · `LAYOUT-405`
- [597 → 405 · Change in Pareto front membership](../review/REVIEW-405.md) → compares → This node · `REVIEW-405`
- [STACK-L · Bracket 597](../evidence/STACK-L.md) → incorporates → This node · `STACK-L`
- [Static check inherited from G1](../evidence/STATIC-G1-A.md) → assesses → This node · `STATIC-G1-A`
- [WD07 · Deflection study](../doc/WD07-STATIC.md) → includes deflection predictions for → This node · `WD07-STATIC`
