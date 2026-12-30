[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 964 · G1

`AMPEL360/LAYOUT-964`

A rejected · B rejected · C rejected

### G1 layout

`0010001111` from R01 to R10. Ribs present · R03, R07, R08, R09, R10. Mass **155.005 g**. Cost index **177.626**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.89771543 | -0.34771543 | 243.41668 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.89771543 | -0.24771543 | 243.41668 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.03237274 | -0.48237274 | 279.92918 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `65a87425c84ef49398d068775b9a281672e316e8873c15522b8989d0924c07cb`
- C · `e2e2c8a06d6578fcb13e5c37a6589fb50692966526f0ebeccff37d67970a8b94`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
