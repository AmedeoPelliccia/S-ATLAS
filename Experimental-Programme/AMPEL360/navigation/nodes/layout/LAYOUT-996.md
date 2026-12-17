[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 996 · G1

`AMPEL360/LAYOUT-996`

A rejected · B rejected · C rejected

### G1 layout

`0010011111` from R01 to R10. Ribs present · R03, R06, R07, R08, R09, R10. Mass **159.510 g**. Cost index **190.554**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.57281790 | -0.02281790 | 249.95326 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.57281790 | 0.07718210 | 249.95326 | 1 | nominal stress, access |
| C | Rejected | 0.65874058 | -0.10874058 | 287.44625 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `ea86e865f799a3a9e1eb1727e58b8a8b43a655102a43dbad26371bc0adc6f7d2`
- C · `3a1c21c401afbb8f75cc5f6fe78301b98e25f258263e52f4af939f93803ca730`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
