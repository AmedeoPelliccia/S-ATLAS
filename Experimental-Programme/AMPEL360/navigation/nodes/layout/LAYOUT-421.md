[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 421 · G1

`AMPEL360/LAYOUT-421`

A on the front · B on the front · C rejected

### G1 layout

`1010010110` from R01 to R10. Ribs present · R01, R03, R06, R08, R09. Mass **157.498 g**. Cost index **182.246**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | On the front | 0.50857848 | 0.04142152 | 99.15670 | 0 | — |
| B | On the front | 0.50857848 | 0.14142152 | 99.15670 | 0 | — |
| C | Rejected | 0.58486525 | -0.03486525 | 114.03021 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `[1, 1.0814456756893756]`. Number of layouts that dominate this candidate in A · 0. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `2045508d4a239f219e3431737f78f2e3336bb5ab53fa6f3c4df4784b97c1dfa0`
- C · `bf2e359c3ba7fd3c26b1793fac0b17e10b4d43ab1754b59e60b9606adc180c71`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`

## Incoming relationships

- [Scenario A · Reference](../scenario/SCENARIO-A.md) → includes on the front → This node · `SCENARIO-A`
- [Scenario B · Higher deflection limit](../scenario/SCENARIO-B.md) → includes on the front → This node · `SCENARIO-B`
- [Bracket 409 · G1](LAYOUT-409.md) → has as its last dominating layout → This node · `LAYOUT-409`
- [Bracket 601 · G1](LAYOUT-601.md) → has as its last dominating layout → This node · `LAYOUT-601`
- [Bracket 853 · G1](LAYOUT-853.md) → has as its last dominating layout → This node · `LAYOUT-853`
