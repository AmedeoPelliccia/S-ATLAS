[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 415 · G1

`AMPEL360/LAYOUT-415`

A rejected · B rejected · C rejected

### G1 layout

`1111100110` from R01 to R10. Ribs present · R01, R02, R03, R04, R05, R08, R09. Mass **166.512 g**. Cost index **229.606**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.45691075 | 0.09308925 | 96.09437 | 1 | access |
| B | Rejected | 0.45691075 | 0.19308925 | 96.09437 | 1 | access |
| C | Rejected | 0.52544736 | 0.02455264 | 110.50853 | 1 | access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `cac5ecb031196b6838f9ca172bd49eb8458af3e0b21e2fbfb870610241fc19ee`
- C · `9b0b028f3354d8c784940503d9f65ac0643996901dedc08261fd27164b08e44a`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
