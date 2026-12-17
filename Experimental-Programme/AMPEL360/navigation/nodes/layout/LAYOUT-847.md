[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 847 · G1

`AMPEL360/LAYOUT-847`

A rejected · B rejected · C rejected

### G1 layout

`1111001011` from R01 to R10. Ribs present · R01, R02, R03, R04, R07, R09, R10. Mass **165.527 g**. Cost index **223.965**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.79254398 | -0.24254398 | 240.68993 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.79254398 | -0.14254398 | 240.68993 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.91142558 | -0.36142558 | 276.79342 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `cc2602f6a89e47245998cbd808a46c617e31a1542e34b8c44c4ac09ce951fded`
- C · `b85140d3b07a1bd8c6686c0f9c9c14f44c524a3c80ea2c4f884f12c597095a83`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
