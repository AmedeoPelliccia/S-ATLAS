[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 285 · G1

`AMPEL360/LAYOUT-285`

A rejected · B rejected · C rejected

### G1 layout

`1011100010` from R01 to R10. Ribs present · R01, R03, R04, R05, R09. Mass **157.044 g**. Cost index **200.952**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.90555753 | -0.35555753 | 237.69395 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.90555753 | -0.25555753 | 237.69395 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.04139116 | -0.49139116 | 273.34805 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `6f28a79cf7304df22fdba8bf97222d7545236051afb35a50d7d4b16b80429b6f`
- C · `9b7f1bc3142fcb1ab22bf153a806d2866d627df33ff8e05353fc0c2f7654e8ec`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
