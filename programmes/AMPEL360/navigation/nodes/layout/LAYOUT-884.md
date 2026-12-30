[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 884 · G1

`AMPEL360/LAYOUT-884`

A rejected · B rejected · C rejected

### G1 layout

`0010111011` from R01 to R10. Ribs present · R03, R05, R06, R07, R09, R10. Mass **158.428 g**. Cost index **201.352**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.59350032 | -0.04350032 | 250.46524 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.59350032 | 0.05649968 | 250.46524 | 0 | nominal stress |
| C | Rejected | 0.68252537 | -0.13252537 | 288.03502 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `b663e6882dd3f33350cdb1851cceb14df82e2ab743e8bbff7329feb5c88431c9`
- C · `77367275946db20eddf20593b99d6997695e36fff8161b98017dd84affc47518`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
