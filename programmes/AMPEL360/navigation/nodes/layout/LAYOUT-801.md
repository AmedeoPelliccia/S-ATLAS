[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 801 · G1

`AMPEL360/LAYOUT-801`

A rejected · B rejected · C rejected

### G1 layout

`1000010011` from R01 to R10. Ribs present · R01, R06, R09, R10. Mass **153.655 g**. Cost index **156.749**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.13249574 | -0.58249574 | 252.91229 | 0 | tip deflection, nominal stress |
| B | Rejected | 1.13249574 | -0.48249574 | 252.91229 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.30237010 | -0.75237010 | 290.84913 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `cc8959be283e3475b3b8fe358f06f9f769e3722265cf77a48be0e93355205547`
- C · `665a97995f5db1a00773ae843ff61e02981350f18d3039e7efd9c328eccab34d`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
