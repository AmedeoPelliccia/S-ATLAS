[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 140 · G1

`AMPEL360/LAYOUT-140`

A rejected · B rejected · C rejected

### G1 layout

`0011000100` from R01 to R10. Ribs present · R03, R04, R08. Mass **152.502 g**. Cost index **142.999**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.29514351 | -0.74514351 | 298.81321 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.29514351 | -0.64514351 | 298.81321 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.48941504 | -0.93941504 | 343.63519 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `d8656f9f27788980d701148ec877839ae5448889cd3dc642751782382c3ab5a1`
- C · `bd328fede0ba0b9f7b628394517de677bbb9a9738fe14a1d93d14d1f30194e41`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
