[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 924 · G1

`AMPEL360/LAYOUT-924`

A rejected · B rejected · C rejected

### G1 layout

`0011100111` from R01 to R10. Ribs present · R03, R04, R05, R08, R09, R10. Mass **160.568 g**. Cost index **192.742**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.56196708 | -0.01196708 | 237.58986 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.56196708 | 0.08803292 | 237.58986 | 1 | nominal stress, access |
| C | Rejected | 0.64626214 | -0.09626214 | 273.22834 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `8bb5228a1aca13ef58ced48de398b46864545ddbcc46f83e33545e2b3379c2fc`
- C · `a3c0c9a32cefd3b2c1b9c764043122d844c57953fc05c7951e71048da4b1d6d9`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
