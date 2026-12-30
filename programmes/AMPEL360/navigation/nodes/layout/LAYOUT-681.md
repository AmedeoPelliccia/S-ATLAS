[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 681 · G1

`AMPEL360/LAYOUT-681`

A on the front · B on the front · C rejected

### G1 layout

`1001010101` from R01 to R10. Ribs present · R01, R04, R06, R08, R10. Mass **160.744 g**. Cost index **157.857**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | On the front | 0.52665913 | 0.02334087 | 88.46503 | 0 | — |
| B | On the front | 0.52665913 | 0.12334087 | 88.46503 | 0 | — |
| C | Rejected | 0.60565800 | -0.05565800 | 101.73478 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `[1, 1.0443187408170502]`. Number of layouts that dominate this candidate in A · 0. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `83ac2f9414a9111f30db873b2658f9e2887c864101d18f4ef88316f8114c1860`
- C · `a7551877eb1d0a17b6c10b8396d514c2a1e08b3b6ec372cbf94cd72c6079e6fc`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`

## Incoming relationships

- [Scenario A · Reference](../scenario/SCENARIO-A.md) → includes on the front → This node · `SCENARIO-A`
- [Scenario B · Higher deflection limit](../scenario/SCENARIO-B.md) → includes on the front → This node · `SCENARIO-B`
- [Bracket 678 · G1](LAYOUT-678.md) → has as its last dominating layout → This node · `LAYOUT-678`
