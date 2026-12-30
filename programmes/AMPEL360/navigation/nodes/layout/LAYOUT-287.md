[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 287 · G1

`AMPEL360/LAYOUT-287`

A rejected · B rejected · C rejected

### G1 layout

`1111100010` from R01 to R10. Ribs present · R01, R02, R03, R04, R05, R09. Mass **162.625 g**. Cost index **218.080**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.88965623 | -0.33965623 | 237.72692 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.88965623 | -0.23965623 | 237.72692 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.02310466 | -0.47310466 | 273.38595 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `016e7fb895f2cf3f1f1090638ba7d191ec22aabf42d84d5d9ef9be804e990adf`
- C · `545e69e7fefef8a040ffb71068b3452fbc1f6b0573cfb834e2f98fa5d76a9da2`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
