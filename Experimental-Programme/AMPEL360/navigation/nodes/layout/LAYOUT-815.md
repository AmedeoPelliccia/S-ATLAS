[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 815 · G1

`AMPEL360/LAYOUT-815`

A rejected · B rejected · C rejected

### G1 layout

`1111010011` from R01 to R10. Ribs present · R01, R02, R03, R04, R06, R09, R10. Mass **167.656 g**. Cost index **215.349**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.79568312 | -0.24568312 | 241.13681 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.79568312 | -0.14568312 | 241.13681 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.91503558 | -0.36503558 | 277.30733 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `4a6df3243c42f5fc0c2fa7eada07fecfddb6d7c8837eab705213269ac98a348b`
- C · `14e8bd8a06444e2c9f0429726ce13488c3722f97932b6c80fed2457cf30cc8d2`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
