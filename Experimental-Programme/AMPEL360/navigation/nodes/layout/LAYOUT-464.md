[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 464 · G1

`AMPEL360/LAYOUT-464`

A rejected · B rejected · C rejected

### G1 layout

`0000101110` from R01 to R10. Ribs present · R05, R07, R08, R09. Mass **151.192 g**. Cost index **165.148**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.26000610 | -0.71000610 | 320.07108 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.26000610 | -0.61000610 | 320.07108 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.44900702 | -0.89900702 | 368.08174 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `006d6466978325aa0ab42a305adafa1195a3c88d104641d14d99778c0fed3624`
- C · `b0d45a1bdd376a767b3e13cf50f28ce0fd0b0f64ebeeb8090dfb47941ba09340`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
