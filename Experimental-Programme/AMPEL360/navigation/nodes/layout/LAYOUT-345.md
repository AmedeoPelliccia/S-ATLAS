[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 345 · G1

`AMPEL360/LAYOUT-345`

A on the front · B on the front · C rejected

### G1 layout

`1001101010` from R01 to R10. Ribs present · R01, R04, R05, R07, R09. Mass **156.132 g**. Cost index **190.359**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | On the front | 0.52643084 | 0.02356916 | 102.79283 | 0 | — |
| B | On the front | 0.52643084 | 0.12356916 | 102.79283 | 0 | — |
| C | Rejected | 0.60539546 | -0.05539546 | 118.21176 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `[1, 1.044771623873932]`. Number of layouts that dominate this candidate in A · 0. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `2d2303404da429ff77d8eb71f9399ffdff971a3c68e26239bade82e374a27a37`
- C · `cce3e35f373863c4a16bca88e237baf5d3e265d0664b53a6b015e9bdec042b8d`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`

## Incoming relationships

- [Scenario A · Reference](../scenario/SCENARIO-A.md) → includes on the front → This node · `SCENARIO-A`
- [Scenario B · Higher deflection limit](../scenario/SCENARIO-B.md) → includes on the front → This node · `SCENARIO-B`
