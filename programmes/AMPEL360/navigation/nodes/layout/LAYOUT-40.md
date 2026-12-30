[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 40 · G1

`AMPEL360/LAYOUT-40`

A rejected · B rejected · C rejected

### G1 layout

`0001010000` from R01 to R10. Ribs present · R04, R06. Mass **149.832 g**. Cost index **117.264**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 2.01569501 | -1.46569501 | 450.39203 | 0 | tip deflection, nominal stress |
| B | Rejected | 2.01569501 | -1.36569501 | 450.39203 | 0 | tip deflection, nominal stress |
| C | Rejected | 2.31804926 | -1.76804926 | 517.95083 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `647ecc9834e746d757f42b51e97498f9be0458c1493bc0ae418898d828dbaf91`
- C · `ea634030886ae18dd6d740d69e689255ae723b677d55187fcf0e665d3c379263`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
