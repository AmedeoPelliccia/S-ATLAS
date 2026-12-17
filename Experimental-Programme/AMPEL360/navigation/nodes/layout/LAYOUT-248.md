[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 248 · G1

`AMPEL360/LAYOUT-248`

A rejected · B rejected · C rejected

### G1 layout

`0001111100` from R01 to R10. Ribs present · R04, R05, R06, R07, R08. Mass **158.899 g**. Cost index **175.658**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.98038426 | -0.43038426 | 296.90489 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.98038426 | -0.33038426 | 296.90489 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.12744190 | -0.57744190 | 341.44062 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `39fef281f93feac4e3f26988a663d82dbb706a4d8834e2cd190c521c0ae6c5d4`
- C · `8c7ba3e41462c22f7d4fbdc44a9393a265015836fc08ad949cc76fa39c5b456f`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
