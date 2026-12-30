[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 662 · G1

`AMPEL360/LAYOUT-662`

A on the front · B on the front · C rejected

### G1 layout

`0110100101` from R01 to R10. Ribs present · R02, R03, R05, R08, R10. Mass **159.087 g**. Cost index **170.280**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | On the front | 0.52181949 | 0.02818051 | 85.13941 | 0 | — |
| B | On the front | 0.52181949 | 0.12818051 | 85.13941 | 0 | — |
| C | Rejected | 0.60009242 | -0.05009242 | 97.91032 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `[1, 1.0540043169250195]`. Number of layouts that dominate this candidate in A · 0. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `eed17ea3d5fa7de0b455bb4815e5a8e2b1192ba38e6ac5c28a73b5fbc44fc17a`
- C · `954d894dde003b466978822fa1aa93da4f030c592d2b9613f6252fc4b73a457e`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`

## Incoming relationships

- [Scenario A · Reference](../scenario/SCENARIO-A.md) → includes on the front → This node · `SCENARIO-A`
- [Scenario B · Higher deflection limit](../scenario/SCENARIO-B.md) → includes on the front → This node · `SCENARIO-B`
- [Bracket 617 · G1](LAYOUT-617.md) → has as its last dominating layout → This node · `LAYOUT-617`
