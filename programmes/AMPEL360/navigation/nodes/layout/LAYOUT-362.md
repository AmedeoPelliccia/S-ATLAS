[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 362 · G1

`AMPEL360/LAYOUT-362`

A on the front · B on the front · C rejected

### G1 layout

`0101011010` from R01 to R10. Ribs present · R02, R04, R06, R07, R09. Mass **159.718 g**. Cost index **160.190**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | On the front | 0.52336530 | 0.02663470 | 103.61252 | 0 | — |
| B | On the front | 0.52336530 | 0.12663470 | 103.61252 | 0 | — |
| C | Rejected | 0.60187009 | -0.05187009 | 119.15439 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `[1, 1.0508912226884775]`. Number of layouts that dominate this candidate in A · 0. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `573f7ad4aa5f28a9c6ede21be81a08d38cac64946d16190dd1fd2aeefdb4fc64`
- C · `bc6e143a3e994890f500a05482e44a1ba29052e0841292dbce428a4cafb61bbd`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`

## Incoming relationships

- [Scenario A · Reference](../scenario/SCENARIO-A.md) → includes on the front → This node · `SCENARIO-A`
- [Scenario B · Higher deflection limit](../scenario/SCENARIO-B.md) → includes on the front → This node · `SCENARIO-B`
