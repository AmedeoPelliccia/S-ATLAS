[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 196 · G1

`AMPEL360/LAYOUT-196`

A rejected · B rejected · C rejected

### G1 layout

`0010001100` from R01 to R10. Ribs present · R03, R07, R08. Mass **149.745 g**. Cost index **150.207**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.28066782 | -0.73066782 | 286.96059 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.28066782 | -0.63066782 | 286.96059 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.47276799 | -0.92276799 | 330.00468 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `a88b5e4f0fcb0dbcea7918779946a93634ba804ca1bab4ad82ae0d0fd2e5f339`
- C · `8fab8af23bcc6bdcdb7e5322121118b3e3ac18ae60eafea77de52c9d90706c58`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
