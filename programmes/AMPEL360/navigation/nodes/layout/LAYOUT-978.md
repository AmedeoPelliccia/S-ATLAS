[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 978 · G1

`AMPEL360/LAYOUT-978`

A rejected · B rejected · C rejected

### G1 layout

`0100101111` from R01 to R10. Ribs present · R02, R05, R07, R08, R09, R10. Mass **160.104 g**. Cost index **187.441**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.78076501 | -0.23076501 | 245.86010 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.78076501 | -0.13076501 | 245.86010 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.89787976 | -0.34787976 | 282.73911 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `4b6a0fafbce96c1cbc1869ff9f48f48b54a71a9901a2cc04fc5009c0408955c7`
- C · `b7259769864ae5f6fe8809346acc862a1dc381a90eb0e34221a4c9bd4f6e69e4`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
