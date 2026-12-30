[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 197 · G1

`AMPEL360/LAYOUT-197`

A rejected · B rejected · C rejected

### G1 layout

`1010001100` from R01 to R10. Ribs present · R01, R03, R07, R08. Mass **153.439 g**. Cost index **176.608**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.17457475 | -0.62457475 | 286.75855 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.17457475 | -0.52457475 | 286.75855 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.35076097 | -0.80076097 | 329.77233 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `caf49619b5cef1140dd8eff7740c4a84fef61f8984ecfcc25e9b11b910d717b6`
- C · `97dc7ff474ecbfd934204af1d95a7c406fd7a3b7c08105608726d9add73bddd8`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
