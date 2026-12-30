[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 682 · G1

`AMPEL360/LAYOUT-682`

A on the front · B on the front · C rejected

### G1 layout

`0101010101` from R01 to R10. Ribs present · R02, R04, R06, R08, R10. Mass **162.631 g**. Cost index **139.583**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | On the front | 0.53321912 | 0.01678088 | 90.50462 | 0 | — |
| B | On the front | 0.53321912 | 0.11678088 | 90.50462 | 0 | — |
| C | Rejected | 0.61320199 | -0.06320199 | 104.08032 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `[1, 1.031470881305903]`. Number of layouts that dominate this candidate in A · 0. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `f65f64d95a4614b0d41b0a7fe8b9d22ceb773f968318f8098e90c742450b991b`
- C · `217112a92e55a3cf55cfcfc60b76ab82e5eda1e6bffc1a821f13effda8e49aba`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`

## Incoming relationships

- [X21 contract · 0.2.0](../doc/X21.md) → compares → This node · `X21`
- [Scenario A · Reference](../scenario/SCENARIO-A.md) → includes on the front → This node · `SCENARIO-A`
- [Scenario B · Higher deflection limit](../scenario/SCENARIO-B.md) → includes on the front → This node · `SCENARIO-B`
- [STACK-I · Bracket 682](../evidence/STACK-I.md) → incorporates → This node · `STACK-I`
- [Static check inherited from G1](../evidence/STATIC-G1-A.md) → assesses → This node · `STATIC-G1-A`
