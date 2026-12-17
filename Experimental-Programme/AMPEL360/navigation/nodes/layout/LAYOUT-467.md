[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 467 · G1

`AMPEL360/LAYOUT-467`

A rejected · B rejected · C rejected

### G1 layout

`1100101110` from R01 to R10. Ribs present · R01, R02, R05, R07, R08, R09. Mass **160.467 g**. Cost index **206.177**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.77464983 | -0.22464983 | 242.85895 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.77464983 | -0.12464983 | 242.85895 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.89084731 | -0.34084731 | 279.28779 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `879b2ad11f535c9cfb43ff37bf54b4a50a3bc4cbb68224e31971353ee02e47bd`
- C · `ced148a557cd57c0af1e202327b4adbe49a1fdfc8e1a0e16962dc0b4eeae5b96`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
