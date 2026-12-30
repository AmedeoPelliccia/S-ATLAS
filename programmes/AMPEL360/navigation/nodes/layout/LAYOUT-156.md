[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 156 · G1

`AMPEL360/LAYOUT-156`

A rejected · B rejected · C rejected

### G1 layout

`0011100100` from R01 to R10. Ribs present · R03, R04, R05, R08. Mass **155.307 g**. Cost index **167.823**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.02437844 | -0.47437844 | 305.75576 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.02437844 | -0.37437844 | 305.75576 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.17803521 | -0.62803521 | 351.61913 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `021a40b47cf4952a770e5ce0814afd42b8b22bbdfc076d90a543287289f251ce`
- C · `0f7eafe42ceb6fb60fbfac9b77ac598ecff2b429703085914bf782015ad8900c`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
