[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 677 · G1

`AMPEL360/LAYOUT-677`

A on the front · B on the front · C rejected

### G1 layout

`1010010101` from R01 to R10. Ribs present · R01, R03, R06, R08, R10. Mass **158.899 g**. Cost index **171.658**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | On the front | 0.53030439 | 0.01969561 | 97.01115 | 0 | — |
| B | On the front | 0.53030439 | 0.11969561 | 97.01115 | 0 | — |
| C | Rejected | 0.60985005 | -0.05985005 | 111.56283 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `[1, 1.0371401983446873]`. Number of layouts that dominate this candidate in A · 0. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `33c40ff28e8192af60302602a3fef0af2f91011eab3f305605141ed8fb51a33b`
- C · `3c277720b3e5b48bab5cc5a2e0ea03fac513f74b70e2420b972de141a4ae7eaf`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`

## Incoming relationships

- [Scenario A · Reference](../scenario/SCENARIO-A.md) → includes on the front → This node · `SCENARIO-A`
- [Scenario B · Higher deflection limit](../scenario/SCENARIO-B.md) → includes on the front → This node · `SCENARIO-B`
- [Bracket 665 · G1](LAYOUT-665.md) → has as its last dominating layout → This node · `LAYOUT-665`
