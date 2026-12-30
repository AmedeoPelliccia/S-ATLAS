[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 908 · G1

`AMPEL360/LAYOUT-908`

A rejected · B rejected · C rejected

### G1 layout

`0011000111` from R01 to R10. Ribs present · R03, R04, R08, R09, R10. Mass **157.762 g**. Cost index **167.919**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.87131753 | -0.32131753 | 236.64953 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.87131753 | -0.22131753 | 236.64953 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.00201516 | -0.45201516 | 272.14696 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `fb6d6805c46e226f9ca61feeee91f828e1ea046b38de9e4810bd47759a267b1d`
- C · `d4d4a23491abff93de9f2b06010a3fa43dfce15752feaedd54cd4f924ec0d2c7`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
