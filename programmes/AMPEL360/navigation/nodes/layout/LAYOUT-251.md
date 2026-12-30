[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 251 · G1

`AMPEL360/LAYOUT-251`

A rejected · B rejected · C rejected

### G1 layout

`1101111100` from R01 to R10. Ribs present · R01, R02, R04, R05, R06, R07, R08. Mass **168.175 g**. Cost index **219.187**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.83000532 | -0.28000532 | 297.10336 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.83000532 | -0.18000532 | 297.10336 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.95450612 | -0.40450612 | 341.66886 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `d5f16d9cf9e8348db4fe708e1705f895ba17c83006eca28ccb573c5ee71a60c5`
- C · `b1f4b8a29b8f76b5d6acefd04675a1a686d9494758a026a5086328f56ad304fc`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
