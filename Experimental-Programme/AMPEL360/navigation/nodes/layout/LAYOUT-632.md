[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 632 · G1

`AMPEL360/LAYOUT-632`

A rejected · B rejected · C rejected

### G1 layout

`0001111001` from R01 to R10. Ribs present · R04, R05, R06, R07, R10. Mass **158.344 g**. Cost index **170.297**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.62209277 | -0.07209277 | 247.32801 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.62209277 | 0.02790723 | 247.32801 | 0 | nominal stress |
| C | Rejected | 0.71540669 | -0.16540669 | 284.42721 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `d82715dd969bdcece25db57bd1edc0eb7997aeb351754d24279bbc203a5918a7`
- C · `ab0edfb3fbfa876b14393e1db46d19e19731e17db00c7fc49ab31d8d5c712feb`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
