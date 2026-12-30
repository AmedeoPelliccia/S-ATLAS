[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 50 · G1

`AMPEL360/LAYOUT-50`

A rejected · B rejected · C rejected

### G1 layout

`0100110000` from R01 to R10. Ribs present · R02, R05, R06. Mass **153.086 g**. Cost index **142.379**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 2.03787706 | -1.48787706 | 436.01343 | 0 | tip deflection, nominal stress |
| B | Rejected | 2.03787706 | -1.38787706 | 436.01343 | 0 | tip deflection, nominal stress |
| C | Rejected | 2.34355862 | -1.79355862 | 501.41544 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `4dafe5b1b94e6396f7885db219e579702751fd1b4e533fb768e9a05a8a64b83c`
- C · `aa43b65392ca0d7f75663a50ebca2a8b7e19a87ad6efde9c1fba32fc16b50cb4`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
