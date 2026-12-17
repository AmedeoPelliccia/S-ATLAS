[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 970 · G1

`AMPEL360/LAYOUT-970`

A rejected · B rejected · C rejected

### G1 layout

`0101001111` from R01 to R10. Ribs present · R02, R04, R07, R08, R09, R10. Mass **162.431 g**. Cost index **174.453**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.77379668 | -0.22379668 | 235.79724 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.77379668 | -0.12379668 | 235.79724 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.88986618 | -0.33986618 | 271.16683 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `058ad877c5112c37cee609577ac0a1126e8a6c89971bbae1823c0078c12a5261`
- C · `921d0d5943eabe38f3d9c802a86a18a71785e3e1981152ec1cbdfc8cc2398100`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
