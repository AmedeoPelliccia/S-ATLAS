[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 618 · G1

`AMPEL360/LAYOUT-618`

A on the front · B on the front · C rejected

### G1 layout

`0101011001` from R01 to R10. Ribs present · R02, R04, R06, R07, R10. Mass **161.120 g**. Cost index **154.601**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | On the front | 0.51682618 | 0.03317382 | 90.25514 | 0 | — |
| B | On the front | 0.51682618 | 0.13317382 | 90.25514 | 0 | — |
| C | Rejected | 0.59435011 | -0.04435011 | 103.79341 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `[1, 1.0641875681603201]`. Number of layouts that dominate this candidate in A · 0. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `fd643e5cbc3a6a1d4c7b8406f361f84e6a958a13879dc47128484d74cd3cd421`
- C · `33d91bafabb4fd6d3ef82fac00296520ee7c1a516486fec3caca8ececdbccfe6`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`

## Incoming relationships

- [Scenario A · Reference](../scenario/SCENARIO-A.md) → includes on the front → This node · `SCENARIO-A`
- [Scenario B · Higher deflection limit](../scenario/SCENARIO-B.md) → includes on the front → This node · `SCENARIO-B`
