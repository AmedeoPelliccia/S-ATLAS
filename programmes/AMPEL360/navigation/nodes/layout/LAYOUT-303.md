[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 303 · G1

`AMPEL360/LAYOUT-303`

A rejected · B rejected · C rejected

### G1 layout

`1111010010` from R01 to R10. Ribs present · R01, R02, R03, R04, R06, R09. Mass **164.325 g**. Cost index **206.184**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.86968853 | -0.31968853 | 243.28541 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.86968853 | -0.21968853 | 243.28541 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.00014181 | -0.45014181 | 279.77822 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `de5acd8460251291d0f1806bad6ffa035180f1c192fc3a0a79bba044a0da355c`
- C · `8469a09906f97021ea904e4aa1d42f8f67c3314a3ec67975bf2ec892da15228b`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
