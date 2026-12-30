[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 243 · G1

`AMPEL360/LAYOUT-243`

A rejected · B rejected · C rejected

### G1 layout

`1100111100` from R01 to R10. Ribs present · R01, R02, R05, R06, R07, R08. Mass **163.042 g**. Cost index **204.850**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.12477108 | -0.57477108 | 298.81634 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.12477108 | -0.47477108 | 298.81634 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.29348674 | -0.74348674 | 343.63879 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `cf13cf0759fc526efa1201e8074971b3675b3b03c4d42a5daf7d6a0815b1d723`
- C · `bf9814acf30310899b373792fd87a38422b83a68078ed87caee093aebf056210`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
