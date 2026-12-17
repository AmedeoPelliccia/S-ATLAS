[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 459 · G1

`AMPEL360/LAYOUT-459`

A rejected · B rejected · C rejected

### G1 layout

`1101001110` from R01 to R10. Ribs present · R01, R02, R04, R07, R08, R09. Mass **162.794 g**. Cost index **195.689**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.78356510 | -0.23356510 | 237.19315 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.78356510 | -0.13356510 | 237.19315 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.90109986 | -0.35109986 | 272.77213 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `03bb2a711e305fe2e3677c60ed8877d02159a8982d8a01b6092dfdf7c5f89068`
- C · `4dac62e90048e08e06c9de686e6b17c6ba267e397f65f9beba0be397ad9d55e1`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
