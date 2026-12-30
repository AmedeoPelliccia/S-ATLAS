[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 190 · G1

`AMPEL360/LAYOUT-190`

A rejected · B rejected · C rejected

### G1 layout

`0111110100` from R01 to R10. Ribs present · R02, R03, R04, R05, R06, R08. Mass **165.393 g**. Cost index **195.378**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.88414699 | -0.33414699 | 306.67132 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.88414699 | -0.23414699 | 306.67132 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.01676904 | -0.46676904 | 352.67201 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `5c7a8df4fd971a3dff01403947833e115804b638524005b8c2bb9dee93aa3e47`
- C · `bede734a8f64af691b4eec758f566b0ff0b4c998afec93a96b2e365b853b2af3`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
