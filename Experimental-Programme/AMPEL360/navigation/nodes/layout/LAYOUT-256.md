[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 256 · G1

`AMPEL360/LAYOUT-256`

A rejected · B rejected · C rejected

### G1 layout

`0000000010` from R01 to R10. Ribs present · R09. Mass **142.125 g**. Cost index **113.254**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 3.42245040 | -2.87245040 | 495.44533 | 0 | tip deflection, nominal stress |
| B | Rejected | 3.42245040 | -2.77245040 | 495.44533 | 0 | tip deflection, nominal stress |
| C | Rejected | 3.93581796 | -3.38581796 | 569.76213 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `6d7d45849cb9a18f19596365646fb4db76e889753832f287f02bc60bb4d178f6`
- C · `2f15410c03144f4babd51a609714d564c0161052f5636373225da04d3a54eb84`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
