[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 538 · G1

`AMPEL360/LAYOUT-538`

A rejected · B rejected · C rejected

### G1 layout

`0101100001` from R01 to R10. Ribs present · R02, R04, R05, R10. Mass **157.045 g**. Cost index **147.453**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.92206326 | -0.37206326 | 248.17674 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.92206326 | -0.27206326 | 248.17674 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.06037275 | -0.51037275 | 285.40326 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `288bb5f0006ebb93841b5ebaca1e8758af43e3396c15aadb0ba9b5748ddeffce`
- C · `5ccedbd68cc3d75667c6846f9f745ee4dda72b87d0c5d4a9b8f3247c0b693abd`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
