[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 386 · G1

`AMPEL360/LAYOUT-386`

A rejected · B rejected · C rejected

### G1 layout

`0100000110` from R01 to R10. Ribs present · R02, R08, R09. Mass **151.592 g**. Cost index **132.908**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.64608437 | -1.09608437 | 353.59774 | 0 | tip deflection, nominal stress |
| B | Rejected | 1.64608437 | -0.99608437 | 353.59774 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.89299702 | -1.34299702 | 406.63740 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `61ed92df010ce31e8b528f1b3f0722f7ddaee3d8b45e1765f606f99edf0e7c9a`
- C · `ab762b63162aaf7f22d30f74aa6d88242a7287d5c904deededb58b566305eafd`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
