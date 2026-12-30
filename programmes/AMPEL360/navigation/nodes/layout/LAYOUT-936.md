[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 936 · G1

`AMPEL360/LAYOUT-936`

A rejected · B rejected · C rejected

### G1 layout

`0001010111` from R01 to R10. Ribs present · R04, R06, R08, R09, R10. Mass **158.979 g**. Cost index **148.710**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.61326437 | -0.06326437 | 246.88662 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.61326437 | 0.03673563 | 246.88662 | 0 | nominal stress |
| C | Rejected | 0.70525403 | -0.15525403 | 283.91961 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `5f408b01a97b1f9abd1b43663e3a6c21afb817b56ea47510542b151d5e3c5b4b`
- C · `2dcf992d3ad076346967fa0627a436730552db384864a35d0946229d39962370`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
