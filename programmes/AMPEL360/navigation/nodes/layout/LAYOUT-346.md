[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 346 · G1

`AMPEL360/LAYOUT-346`

A on the front · B on the front · C rejected

### G1 layout

`0101101010` from R01 to R10. Ribs present · R02, R04, R05, R07, R09. Mass **158.019 g**. Cost index **172.085**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | On the front | 0.53269098 | 0.01730902 | 102.88334 | 0 | — |
| B | On the front | 0.53269098 | 0.11730902 | 102.88334 | 0 | — |
| C | Rejected | 0.61259462 | -0.06259462 | 118.31584 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `[1, 1.0324935548127214]`. Number of layouts that dominate this candidate in A · 0. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `7b070eb92a210ab6d402b968a55fbbfa85383875b9293c555d84bff674650450`
- C · `f7535177447f927da461a19a0bd2599bf155fda5a303710b1dd6034ef8433ad1`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`

## Incoming relationships

- [Scenario A · Reference](../scenario/SCENARIO-A.md) → includes on the front → This node · `SCENARIO-A`
- [Scenario B · Higher deflection limit](../scenario/SCENARIO-B.md) → includes on the front → This node · `SCENARIO-B`
