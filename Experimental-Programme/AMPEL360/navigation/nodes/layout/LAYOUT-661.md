[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 661 · G1

`AMPEL360/LAYOUT-661`

A on the front · B on the front · C rejected

### G1 layout

`1010100101` from R01 to R10. Ribs present · R01, R03, R05, R08, R10. Mass **157.200 g**. Cost index **183.553**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | On the front | 0.53705059 | 0.01294941 | 95.03737 | 0 | — |
| B | On the front | 0.53705059 | 0.11294941 | 95.03737 | 0 | — |
| C | Rejected | 0.61760818 | -0.06760818 | 109.29297 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `[1, 1.0241120881669752]`. Number of layouts that dominate this candidate in A · 0. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `88dee3801e0e813deaa6c4b6ccd8df75a31c888ef428fa63682852a03a9cc390`
- C · `30142359cedd1212516dc83c10a067a1a6aff0f1eb3744264e95cbad5b91743b`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`

## Incoming relationships

- [Scenario A · Reference](../scenario/SCENARIO-A.md) → includes on the front → This node · `SCENARIO-A`
- [Scenario B · Higher deflection limit](../scenario/SCENARIO-B.md) → includes on the front → This node · `SCENARIO-B`
- [Bracket 613 · G1](LAYOUT-613.md) → has as its last dominating layout → This node · `LAYOUT-613`
