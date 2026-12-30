[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 783 · G1

`AMPEL360/LAYOUT-783`

A rejected · B rejected · C rejected

### G1 layout

`1111000011` from R01 to R10. Ribs present · R01, R02, R03, R04, R09, R10. Mass **163.151 g**. Cost index **204.921**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.59615784 | -1.04615784 | 384.30673 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.59615784 | -0.94615784 | 384.30673 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.83558152 | -1.28558152 | 441.95273 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `d535e99dbfb50fb7d20050a0f24473555f550293d158968efd2c87770eae6cf7`
- C · `3711ddae72d8c3d541f1e9d99b82e94d194084e5079875946a8096026b8bff22`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
