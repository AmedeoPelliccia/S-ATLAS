[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 332 · G1

`AMPEL360/LAYOUT-332`

A rejected · B rejected · C rejected

### G1 layout

`0011001010` from R01 to R10. Ribs present · R03, R04, R07, R09. Mass **152.920 g**. Cost index **166.271**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.93737522 | -0.38737522 | 246.10167 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.93737522 | -0.28737522 | 246.10167 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.07798150 | -0.52798150 | 283.01692 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `f25acf06bc7f9a43c637d729f90c1698b5817b59908d5daa7fb57a7ed7151c49`
- C · `c9d2c352ef05d88e06094ec252ce5a874b30610a1fefc439c8daef43ab859f56`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
