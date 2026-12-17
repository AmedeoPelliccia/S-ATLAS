[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 716 · G1

`AMPEL360/LAYOUT-716`

A rejected · B rejected · C rejected

### G1 layout

`0011001101` from R01 to R10. Ribs present · R03, R04, R07, R08, R10. Mass **158.209 g**. Cost index **171.209**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.85148630 | -0.30148630 | 234.70203 | 2 | tip deflection, nominal stress, access |
| B | Rejected | 0.85148630 | -0.20148630 | 234.70203 | 2 | tip deflection, nominal stress, access |
| C | Rejected | 0.97920924 | -0.42920924 | 269.90734 | 2 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `eefc252c832a5e5259d691536b7de4fc1743ee742a2fcab23af41f5f78655755`
- C · `2e9818bd110b28dcd8d4a80c1093748657fc09962dad20c271de9dfdcd79eba5`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
