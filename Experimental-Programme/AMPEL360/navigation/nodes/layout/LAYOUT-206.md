[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 206 · G1

`AMPEL360/LAYOUT-206`

A rejected · B rejected · C rejected

### G1 layout

`0111001100` from R01 to R10. Ribs present · R02, R03, R04, R07, R08. Mass **160.458 g**. Cost index **176.671**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.10368181 | -0.55368181 | 287.23551 | 2 | tip deflection, nominal stress, access |
| B | Rejected | 1.10368181 | -0.45368181 | 287.23551 | 2 | tip deflection, nominal stress, access |
| C | Rejected | 1.26923408 | -0.71923408 | 330.32083 | 2 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `5e754f31ac0272f774dfba59113098755b8b9f59d47ade7d2f3df8647a01bad7`
- C · `30fec59cdc3101eca32802814c0d467a0196a74ca90b401e1ea3db7a2236e827`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
