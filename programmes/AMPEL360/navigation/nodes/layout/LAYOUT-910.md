[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 910 · G1

`AMPEL360/LAYOUT-910`

A rejected · B rejected · C rejected

### G1 layout

`0111000111` from R01 to R10. Ribs present · R02, R03, R04, R08, R09, R10. Mass **163.344 g**. Cost index **181.046**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.77745669 | -0.22745669 | 234.44654 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.77745669 | -0.12745669 | 234.44654 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.89407520 | -0.34407520 | 269.61352 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `ff1903599ec0310942277b5ad191e85ac29cc0d0ddf427be81d45c8412f3b782`
- C · `83f903efade6a2dee92bf438672c0f7cce34f0f4d26eabcd3bd698946c12f911`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
