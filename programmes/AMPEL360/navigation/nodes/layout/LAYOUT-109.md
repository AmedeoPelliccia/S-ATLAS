[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 109 · G1

`AMPEL360/LAYOUT-109`

A rejected · B rejected · C rejected

### G1 layout

`1011011000` from R01 to R10. Ribs present · R01, R03, R04, R06, R07. Mass **159.190 g**. Cost index **194.846**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.92937952 | -0.37937952 | 310.23218 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.92937952 | -0.27937952 | 310.23218 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.06878645 | -0.51878645 | 356.76701 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `b028fb05a7b1dd89cb5ca2673e0b43883514bf9da98de58e9377fb5838fa2515`
- C · `44cbca9071ac7de228481198a66dfc48457d9eede8a0542cadfa500caab90311`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
