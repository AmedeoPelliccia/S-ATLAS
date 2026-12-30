[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 976 · G1

`AMPEL360/LAYOUT-976`

A rejected · B rejected · C rejected

### G1 layout

`0000101111` from R01 to R10. Ribs present · R05, R07, R08, R09, R10. Mass **154.523 g**. Cost index **176.813**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.22775447 | -0.67775447 | 320.08063 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.22775447 | -0.57775447 | 320.08063 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.41191764 | -0.86191764 | 368.09272 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `5724adf9d63882d53ca984642130a4878787d1a64c674ecf13a6fa7afc13f9ed`
- C · `584b44ee91953e2e1f657358cae446e42ec3d05893bfaa33a5f4546a0eacd223`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
