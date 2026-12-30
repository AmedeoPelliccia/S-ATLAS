[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 542 · G1

`AMPEL360/LAYOUT-542`

A rejected · B rejected · C rejected

### G1 layout

`0111100001` from R01 to R10. Ribs present · R02, R03, R04, R05, R10. Mass **160.333 g**. Cost index **177.090**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.90381896 | -0.35381896 | 248.49886 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.90381896 | -0.25381896 | 248.49886 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.03939180 | -0.48939180 | 285.77369 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `c3ca20353f1d94e2612581a974d94912051b143a6e5184a08024378f9dd95548`
- C · `615b261758cd4b5cf2a13842b2799d0cb2c647455045e9190ac371ee404eba83`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
