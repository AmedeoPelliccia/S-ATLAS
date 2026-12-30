[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 598 · G1

`AMPEL360/LAYOUT-598`

A on the front · B on the front · C rejected

### G1 layout

`0110101001` from R01 to R10. Ribs present · R02, R03, R05, R07, R10. Mass **157.576 g**. Cost index **180.297**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | On the front | 0.53366093 | 0.01633907 | 92.41975 | 0 | — |
| B | On the front | 0.53366093 | 0.11633907 | 92.41975 | 0 | — |
| C | Rejected | 0.61371007 | -0.06371007 | 106.28271 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `[1, 1.0306169502164837]`. Number of layouts that dominate this candidate in A · 0. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `634bc94478eaed8289e1373b6a33b20b28f62c801be0fa1906811cf80aafd076`
- C · `5ea7635824588ed1bb452f773d2c2b71bfd53e1fea3c712d298368d88475064a`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`

## Incoming relationships

- [Scenario A · Reference](../scenario/SCENARIO-A.md) → includes on the front → This node · `SCENARIO-A`
- [Scenario B · Higher deflection limit](../scenario/SCENARIO-B.md) → includes on the front → This node · `SCENARIO-B`
- [Bracket 406 · G1](LAYOUT-406.md) → has as its last dominating layout → This node · `LAYOUT-406`
