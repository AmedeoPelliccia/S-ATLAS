[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 460 · G1

`AMPEL360/LAYOUT-460`

A rejected · B rejected · C rejected

### G1 layout

`0011001110` from R01 to R10. Ribs present · R03, R04, R07, R08, R09. Mass **156.807 g**. Cost index **179.297**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.84240718 | -0.29240718 | 233.68205 | 2 | tip deflection, nominal stress, access |
| B | Rejected | 0.84240718 | -0.19240718 | 233.68205 | 2 | tip deflection, nominal stress, access |
| C | Rejected | 0.96876826 | -0.41876826 | 268.73436 | 2 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `f286bc53826423ca7daeaec5fef208ebf68d7232df01e6a3e5124189c2f2ec38`
- C · `eca4d4f139df46a42715aa0899044ff06c4b6d6e4b6421ff86193732be92a744`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
