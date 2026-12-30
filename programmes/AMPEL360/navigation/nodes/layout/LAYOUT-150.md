[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 150 · G1

`AMPEL360/LAYOUT-150`

A rejected · B rejected · C rejected

### G1 layout

`0110100100` from R01 to R10. Ribs present · R02, R03, R05, R08. Mass **155.756 g**. Cost index **165.114**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.93436651 | -0.38436651 | 305.83236 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.93436651 | -0.28436651 | 305.83236 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.07452149 | -0.52452149 | 351.70722 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `b1d9bbef85b445d50793b3b264cc13341ad795db225d5a57ade7c0eb225dc9c4`
- C · `00d9b3a52fd5eb03450f20f45b3fa19d522da0fa3c07dac2eae155709fbfeaec`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
