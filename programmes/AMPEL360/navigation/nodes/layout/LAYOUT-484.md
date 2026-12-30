[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 484 · G1

`AMPEL360/LAYOUT-484`

A rejected · B rejected · C rejected

### G1 layout

`0010011110` from R01 to R10. Ribs present · R03, R06, R07, R08, R09. Mass **156.179 g**. Cost index **178.889**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.60524170 | -0.05524170 | 249.88531 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.60524170 | 0.04475830 | 249.88531 | 1 | nominal stress, access |
| C | Rejected | 0.69602795 | -0.14602795 | 287.36810 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `ff0c6f963cef19667e8e801b976f1fa1ea60b0e6d03c69ba69fff8738ea22aef`
- C · `a0f7a3664c56b66cf1abecde8e841dd5daccabe8f2ee6db7b990d6f7d9f50f8a`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
