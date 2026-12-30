[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 349 · G1

`AMPEL360/LAYOUT-349`

A rejected · B rejected · C rejected

### G1 layout

`1011101010` from R01 to R10. Ribs present · R01, R03, R04, R05, R07, R09. Mass **159.420 g**. Cost index **217.496**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.51193901 | 0.03806099 | 102.78598 | 1 | access |
| B | Rejected | 0.51193901 | 0.13806099 | 102.78598 | 1 | access |
| C | Rejected | 0.58872986 | -0.03872986 | 118.20388 | 1 | tip deflection, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `9bff298e13a1d6b74587683e1ff5ac2d8e5be9ab28a7a0f8f4f07579d9a75f39`
- C · `603e7c1e1618dfb2cf004ab23043bc9a06c689ba01ce7dd76fbd9848380b0c5c`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
