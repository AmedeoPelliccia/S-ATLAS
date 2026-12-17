[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 704 · G1

`AMPEL360/LAYOUT-704`

A rejected · B rejected · C rejected

### G1 layout

`0000001101` from R01 to R10. Ribs present · R07, R08, R10. Mass **149.788 g**. Cost index **134.735**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 2.18375715 | -1.63375715 | 404.82361 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 2.18375715 | -1.53375715 | 404.82361 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 2.51132073 | -1.96132073 | 465.54715 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `3ce01b72735fe5adf84dc887d7ff6eaeb84e4f961404715d6f025680b66d3f84`
- C · `3a4cb8655dfb4f6cd9c4ee358546297c54e02293d8abed9905145c12e7b7d759`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
