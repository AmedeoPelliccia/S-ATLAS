[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 657 · G1

`AMPEL360/LAYOUT-657`

A rejected · B rejected · C rejected

### G1 layout

`1000100101` from R01 to R10. Ribs present · R01, R05, R08, R10. Mass **153.912 g**. Cost index **160.416**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.86884910 | -0.31884910 | 231.72804 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.86884910 | -0.21884910 | 231.72804 | 0 | tip deflection, nominal stress |
| C | Rejected | 0.99917647 | -0.44917647 | 266.48725 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `6b3d329acf9b048af53c3ab12c83a7d4b79be01822ed540c604218c379033cf5`
- C · `ca5e00a41cacdf86c0fd5c83c12210cab2d5a3738391d6d8f44d1a3562af106e`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
