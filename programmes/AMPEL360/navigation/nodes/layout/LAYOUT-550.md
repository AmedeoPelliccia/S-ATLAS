[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 550 · G1

`AMPEL360/LAYOUT-550`

A rejected · B rejected · C rejected

### G1 layout

`0110010001` from R01 to R10. Ribs present · R02, R03, R06, R10. Mass **156.900 g**. Cost index **151.858**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.89861160 | -0.34861160 | 235.96519 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.89861160 | -0.24861160 | 235.96519 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.03340334 | -0.48340334 | 271.35997 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `bcaec2e22a4077bb09ead33b14ff35e6fcf2ebf0c426ecb6dad16f9a94a6da3a`
- C · `063b1588ec1c68cb56e7eaa37feccc7e163bf7b06c9540ea0a2ab57b892acc5a`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
