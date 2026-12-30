[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 765 · G1

`AMPEL360/LAYOUT-765`

A rejected · B rejected · C rejected

### G1 layout

`1011111101` from R01 to R10. Ribs present · R01, R03, R04, R05, R06, R07, R08, R10. Mass **169.213 g**. Cost index **241.861**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.43103623 | 0.11896377 | 91.68535 | 2 | access |
| B | Rejected | 0.43103623 | 0.21896377 | 91.68535 | 2 | access |
| C | Rejected | 0.49569166 | 0.05430834 | 105.43815 | 2 | access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `f1522a4eb7cf7e2b8a6cbb88a7f8951d353967a7e03d18f71e60cc38499af827`
- C · `605a05583b0fc8f3172d93f197bb7207c4dab0f8695a997f1215519911963b93`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
