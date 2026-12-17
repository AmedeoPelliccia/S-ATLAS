[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 497 · G1

`AMPEL360/LAYOUT-497`

A rejected · B rejected · C rejected

### G1 layout

`1000111110` from R01 to R10. Ribs present · R01, R05, R06, R07, R08, R09. Mass **159.390 g**. Cost index **205.977**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.76372963 | -0.21372963 | 242.17523 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.76372963 | -0.11372963 | 242.17523 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.87828907 | -0.32828907 | 278.50151 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `6b4ee4cd49836ea99bffad0290cad188114fc12591a2b4caf4b7e85b908535cc`
- C · `240bbe1e50583415c01cb72e001b0f9935695b558379072e82136abe2cedb50f`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
