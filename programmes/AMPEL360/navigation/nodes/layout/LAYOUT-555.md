[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 555 · G1

`AMPEL360/LAYOUT-555`

A rejected · B rejected · C rejected

### G1 layout

`1101010001` from R01 to R10. Ribs present · R01, R02, R04, R06, R10. Mass **162.439 g**. Cost index **165.958**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.89975385 | -0.34975385 | 237.24203 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.89975385 | -0.24975385 | 237.24203 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.03471693 | -0.48471693 | 272.82833 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `9fca67eeb55e0924246ae9ece51e66e5b876228abc8a6d1c85a9638676808eea`
- C · `ca0b2b4f026a6c6fafa4dd7eed3aca9c6a74f039d9117c8015802fb4dfaeea88`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
