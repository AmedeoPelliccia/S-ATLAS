[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 557 · G1

`AMPEL360/LAYOUT-557`

A rejected · B rejected · C rejected

### G1 layout

`1011010001` from R01 to R10. Ribs present · R01, R03, R04, R06, R10. Mass **160.146 g**. Cost index **180.968**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.88963319 | -0.33963319 | 237.39728 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.88963319 | -0.23963319 | 237.39728 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.02307817 | -0.47307817 | 273.00687 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `8794987586d571c884ceaf948bef2be83b5539b9054bd9666aaaac9c655a59df`
- C · `ca50a628d4f9868120910bcd2da8aa3ea7281ea5dc40655c2300ed4d0b0b05e6`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
