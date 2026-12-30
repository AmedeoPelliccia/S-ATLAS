[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 979 · G1

`AMPEL360/LAYOUT-979`

A rejected · B rejected · C rejected

### G1 layout

`1100101111` from R01 to R10. Ribs present · R01, R02, R05, R07, R08, R09, R10. Mass **163.798 g**. Cost index **217.842**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.74265979 | -0.19265979 | 242.66032 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.74265979 | -0.09265979 | 242.66032 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.85405876 | -0.30405876 | 279.05937 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `d19b86551dd377e51b9ee0e9f2217c917a56ae9e4a6738883b26f52d6144db4e`
- C · `db369dd94ba90a712b3fc7e28e2d072f8f5601d20a06318f054bd9627f65a68b`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
