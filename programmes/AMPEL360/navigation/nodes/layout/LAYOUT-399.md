[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 399 · G1

`AMPEL360/LAYOUT-399`

A rejected · B rejected · C rejected

### G1 layout

`1111000110` from R01 to R10. Ribs present · R01, R02, R03, R04, R08, R09. Mass **163.707 g**. Cost index **204.782**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.79097203 | -0.24097203 | 236.52651 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.79097203 | -0.14097203 | 236.52651 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.90961783 | -0.35961783 | 272.00548 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `111279e5cc24e73b0ad4abd0cab39ed4c8fcc812d9461db6bc7966376cdace9d`
- C · `6b48d46c29cc94552beaabd89eb198030b23f2c595039dd7ec15a87a1f9c210d`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
