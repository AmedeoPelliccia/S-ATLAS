[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 813 · G1

`AMPEL360/LAYOUT-813`

A rejected · B rejected · C rejected

### G1 layout

`1011010011` from R01 to R10. Ribs present · R01, R03, R04, R06, R09, R10. Mass **162.075 g**. Cost index **198.222**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.81309213 | -0.26309213 | 241.13046 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.81309213 | -0.16309213 | 241.13046 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.93505595 | -0.38505595 | 277.30003 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `ae8079fb5bd2593251c62663c31b1d0c005d163d1d703f69aa26091d8a30a3f0`
- C · `58c2888c7678bbd823eb7f01a624d7604c554ccbdfde8af72a043a5f327d6e69`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
