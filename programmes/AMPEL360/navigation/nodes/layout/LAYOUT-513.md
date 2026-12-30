[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 513 · G1

`AMPEL360/LAYOUT-513`

A rejected · B rejected · C rejected

### G1 layout

`1000000001` from R01 to R10. Ribs present · R01, R10. Mass **147.221 g**. Cost index **131.567**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 2.79196908 | -2.24196908 | 474.21532 | 0 | tip deflection, nominal stress |
| B | Rejected | 2.79196908 | -2.14196908 | 474.21532 | 0 | tip deflection, nominal stress |
| C | Rejected | 3.21076444 | -2.66076444 | 545.34762 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `802f01c0acc20745b7c7f9a69f9de47d428e81dfec6a98ad5744cc12bceea4c8`
- C · `74b8d1a61e74cac387b630d2c6ec095e776fe6298ee131d7c046c1538ca51b8b`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
