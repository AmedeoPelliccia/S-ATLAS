[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 239 · G1

`AMPEL360/LAYOUT-239`

A rejected · B rejected · C rejected

### G1 layout

`1111011100` from R01 to R10. Ribs present · R01, R02, R03, R04, R06, R07, R08. Mass **168.657 g**. Cost index **222.500**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.82861746 | -0.27861746 | 295.98259 | 2 | tip deflection, nominal stress, access |
| B | Rejected | 0.82861746 | -0.17861746 | 295.98259 | 2 | tip deflection, nominal stress, access |
| C | Rejected | 0.95291008 | -0.40291008 | 340.37997 | 2 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `072e2993b6ef327cdb9dcc2c25123d0e1fdd38dd5725860c6514839271617492`
- C · `98d99739d7d26689ad77d25759ea07afa7125b716d371398dc6856ee5afdd7c1`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
