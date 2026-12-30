[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 316 · G1

`AMPEL360/LAYOUT-316`

A rejected · B rejected · C rejected

### G1 layout

`0011110010` from R01 to R10. Ribs present · R03, R04, R05, R06, R09. Mass **157.855 g**. Cost index **186.479**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.96174023 | -0.41174023 | 239.48544 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.96174023 | -0.31174023 | 239.48544 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.10600126 | -0.55600126 | 275.40825 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `5ff6ffa5d684656eacde1908436d159f50174ef308f19be1688eb13389a60609`
- C · `f84d9fbb481680050430698465195acbdfd6e30048b183e6d8806d38a168237e`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
