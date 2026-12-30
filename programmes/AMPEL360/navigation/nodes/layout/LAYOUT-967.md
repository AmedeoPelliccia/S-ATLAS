[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 967 · G1

`AMPEL360/LAYOUT-967`

A rejected · B rejected · C rejected

### G1 layout

`1110001111` from R01 to R10. Ribs present · R01, R02, R03, R07, R08, R09, R10. Mass **164.281 g**. Cost index **221.155**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.77026133 | -0.22026133 | 246.37204 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.77026133 | -0.12026133 | 246.37204 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.88580053 | -0.33580053 | 283.32785 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `6e7ff772881e2e2ac8553a49235367ea44f548e470505c35c646e55011478972`
- C · `c6557ae722ae8adf4c60bd16e043a24b5adc328e7171aef78aff1477ff40dcb3`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
