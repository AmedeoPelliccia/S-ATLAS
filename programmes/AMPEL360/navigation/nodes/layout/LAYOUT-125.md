[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 125 · G1

`AMPEL360/LAYOUT-125`

A rejected · B rejected · C rejected

### G1 layout

`1011111000` from R01 to R10. Ribs present · R01, R03, R04, R05, R06, R07. Mass **161.995 g**. Cost index **221.170**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.91358340 | -0.36358340 | 310.94691 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.91358340 | -0.26358340 | 310.94691 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.05062091 | -0.50062091 | 357.58895 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `63aa670fbd4b7bc88720c84ad88d0dde21e4da8bb052b0c52625c23dcd420d13`
- C · `7929dbc37d001cd2a241dc72be77500961efc914b63d7ae72d92af1fb8917010`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
