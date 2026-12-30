[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 397 · G1

`AMPEL360/LAYOUT-397`

A rejected · B rejected · C rejected

### G1 layout

`1011000110` from R01 to R10. Ribs present · R01, R03, R04, R08, R09. Mass **158.126 g**. Cost index **187.655**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.80332532 | -0.25332532 | 235.41743 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.80332532 | -0.15332532 | 235.41743 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.92382412 | -0.37382412 | 270.73004 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `77a6ce66630a2d5fd8be5d714af964caa5388051929dbd7d99024938d4a9fcbd`
- C · `9a53009473823a7eeff025ca761b30b099201855f21766bad1fc9dd14487b954`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
