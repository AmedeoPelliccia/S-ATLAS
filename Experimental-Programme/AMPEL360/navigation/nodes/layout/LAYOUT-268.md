[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 268 · G1

`AMPEL360/LAYOUT-268`

A rejected · B rejected · C rejected

### G1 layout

`0011000010` from R01 to R10. Ribs present · R03, R04, R09. Mass **150.545 g**. Cost index **149.727**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.78349756 | -1.23349756 | 390.20949 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.78349756 | -1.13349756 | 390.20949 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 2.05102220 | -1.50102220 | 448.74091 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `45de32c63458b6760f061564ab44093e833d4c976fcec52377dd4dd8b6993eec`
- C · `b429fc87892cbbbb54bd2d90bf3720c4aa280c4b1b2dc8375c0c87db3d6c4a67`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
