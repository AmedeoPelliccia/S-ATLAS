[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 221 · G1

`AMPEL360/LAYOUT-221`

A rejected · B rejected · C rejected

### G1 layout

`1011101100` from R01 to R10. Ribs present · R01, R03, R04, R05, R07, R08. Mass **161.377 g**. Cost index **217.268**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.84769418 | -0.29769418 | 296.36436 | 2 | tip deflection, nominal stress, access |
| B | Rejected | 0.84769418 | -0.19769418 | 296.36436 | 2 | tip deflection, nominal stress, access |
| C | Rejected | 0.97484831 | -0.42484831 | 340.81902 | 2 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `189c8ee5e153a6c225ed7d7f48291cfc14a07400cea38941c09138cdc7f76fab`
- C · `0166e4c502b87f8e30c89c0c265ce9277efb2a95c2f04f137cfc752beee11cac`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
