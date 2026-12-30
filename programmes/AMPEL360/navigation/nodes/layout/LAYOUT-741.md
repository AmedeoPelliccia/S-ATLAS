[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 741 · G1

`AMPEL360/LAYOUT-741`

A rejected · B rejected · C rejected

### G1 layout

`1010011101` from R01 to R10. Ribs present · R01, R03, R06, R07, R08, R10. Mass **161.275 g**. Cost index **197.202**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.48354154 | 0.06645846 | 97.14084 | 1 | access |
| B | Rejected | 0.48354154 | 0.16645846 | 97.14084 | 1 | access |
| C | Rejected | 0.55607277 | -0.00607277 | 111.71197 | 1 | tip deflection, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `fc221e95df62a7bacc1082423c41e63d7130cf71939ee86cf4478250530f64d2`
- C · `b8156c06018cadfa05c12aa67a3f7331e241ef03b6529354a5ac947f7e0e78d6`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
