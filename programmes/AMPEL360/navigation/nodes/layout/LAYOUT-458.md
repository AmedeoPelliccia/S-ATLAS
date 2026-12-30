[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 458 · G1

`AMPEL360/LAYOUT-458`

A rejected · B rejected · C rejected

### G1 layout

`0101001110` from R01 to R10. Ribs present · R02, R04, R07, R08, R09. Mass **159.100 g**. Cost index **162.788**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.80153620 | -0.25153620 | 237.32275 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.80153620 | -0.15153620 | 237.32275 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.92176663 | -0.37176663 | 272.92117 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `83675becea2ab854a6777677452554cede2bd7deaadbf74d201e63e91aa13b92`
- C · `1c4acb27f5e90624665608af2b87430bfa03befab2b48467ddd1116d27a47f6e`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
