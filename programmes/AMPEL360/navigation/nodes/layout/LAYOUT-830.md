[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 830 · G1

`AMPEL360/LAYOUT-830`

A rejected · B rejected · C rejected

### G1 layout

`0111110011` from R01 to R10. Ribs present · R02, R03, R04, R05, R06, R09, R10. Mass **166.767 g**. Cost index **208.771**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.75822692 | -0.20822692 | 234.80080 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.75822692 | -0.10822692 | 234.80080 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.87196096 | -0.32196096 | 270.02092 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `dbeae569ea9da1085d53f9b7fb1498003112b57035b077df9c13379d4bb8add8`
- C · `7b5d2b9419b7e852e54aa14a66c3cf6271a839997701910b10c0856e9f5f1813`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
