[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 350 · G1

`AMPEL360/LAYOUT-350`

A rejected · B rejected · C rejected

### G1 layout

`0111101010` from R01 to R10. Ribs present · R02, R03, R04, R05, R07, R09. Mass **161.306 g**. Cost index **201.722**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.50985876 | 0.04014124 | 102.86929 | 1 | access |
| B | Rejected | 0.50985876 | 0.14014124 | 102.86929 | 1 | access |
| C | Rejected | 0.58633758 | -0.03633758 | 118.29968 | 1 | tip deflection, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `5f272433dd3fd35ad9da2e37b02a0e664a9b757379f6bea68e44c2767f5600d3`
- C · `c1f3b9ba56154e16fb77955cee29021fdc3dac00acc462e001261991479fb594`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
