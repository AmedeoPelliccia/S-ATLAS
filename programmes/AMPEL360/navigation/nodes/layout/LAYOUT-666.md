[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 666 · G1

`AMPEL360/LAYOUT-666`

A on the front · B on the front · C rejected

### G1 layout

`0101100101` from R01 to R10. Ribs present · R02, R04, R05, R08, R10. Mass **160.932 g**. Cost index **156.479**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | On the front | 0.51429684 | 0.03570316 | 92.51278 | 0 | — |
| B | On the front | 0.51429684 | 0.13570316 | 92.51278 | 0 | — |
| C | Rejected | 0.59144136 | -0.04144136 | 106.38970 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `[1, 1.0694213148677647]`. Number of layouts that dominate this candidate in A · 0. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `cacb39ca37ad82bd014da9906b2df9d65fdcc139c90b4050159b7c0ecc035c61`
- C · `bd8bccc33a28d72a1fb90407ed52113069d3c46d8051e62f363d57617ba73a5f`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`

## Incoming relationships

- [Scenario A · Reference](../scenario/SCENARIO-A.md) → includes on the front → This node · `SCENARIO-A`
- [Scenario B · Higher deflection limit](../scenario/SCENARIO-B.md) → includes on the front → This node · `SCENARIO-B`
