[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 271 · G1

`AMPEL360/LAYOUT-271`

A rejected · B rejected · C rejected

### G1 layout

`1111000010` from R01 to R10. Ribs present · R01, R02, R03, R04, R09. Mass **159.820 g**. Cost index **195.756**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.69083614 | -1.14083614 | 394.30484 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.69083614 | -1.04083614 | 394.30484 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.94446156 | -1.39446156 | 453.45057 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `c0161d2ab262270702cc16113d67c660b6907efd0091c74c6f502b745993224b`
- C · `82b38229a9e22c92b59d2bb026955825f9f8bb1398d49938c039206c6ad4eba3`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
