[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 782 · G1

`AMPEL360/LAYOUT-782`

A rejected · B rejected · C rejected

### G1 layout

`0111000011` from R01 to R10. Ribs present · R02, R03, R04, R09, R10. Mass **159.457 g**. Cost index **172.020**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.60525570 | -1.05525570 | 383.91748 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.60525570 | -0.95525570 | 383.91748 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.84604405 | -1.29604405 | 441.50510 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `9cba1828d82c8e5e5298f3015a9a0cb59cefb44f3c660bd9921124cd2a4104e6`
- C · `adcf6b3df591e86f869809f518a74c41f545acaa323e65e5a4f9ab07db5c820c`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
