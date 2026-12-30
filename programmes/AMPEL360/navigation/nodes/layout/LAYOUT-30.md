[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 30 · G1

`AMPEL360/LAYOUT-30`

A rejected · B rejected · C rejected

### G1 layout

`0111100000` from R01 to R10. Ribs present · R02, R03, R04, R05. Mass **157.002 g**. Cost index **171.924**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.86905235 | -1.31905235 | 453.62803 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.86905235 | -1.21905235 | 453.62803 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 2.14941020 | -1.59941020 | 521.67223 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `15cc8f3db21b527cb5f9b51956dfa9030d8a3914b3c676dbd015d7147aedbdee`
- C · `e1302330bf2f4f89484e5b3cf5884cafa026c800a402cdffbb3d0050b673f71b`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
