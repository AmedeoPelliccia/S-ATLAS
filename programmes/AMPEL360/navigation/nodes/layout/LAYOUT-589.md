[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 589 · G1

`AMPEL360/LAYOUT-589`

A rejected · B rejected · C rejected

### G1 layout

`1011001001` from R01 to R10. Ribs present · R01, R03, R04, R07, R10. Mass **158.016 g**. Cost index **189.584**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.83586422 | -0.28586422 | 242.34107 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.83586422 | -0.18586422 | 242.34107 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.96124385 | -0.41124385 | 278.69223 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `b18ff2e1d9ef3008912ab8b969f64a726e038b38fe07123c528c03f3617f690e`
- C · `9d76bdf63795488d4a1d72fa10d3a20d82e641334ebb4cc06bc684c75f19b608`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
