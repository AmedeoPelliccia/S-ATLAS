[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 128 · G1

`AMPEL360/LAYOUT-128`

A rejected · B rejected · C rejected

### G1 layout

`0000000100` from R01 to R10. Ribs present · R08. Mass **144.082 g**. Cost index **106.526**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 2.62508196 | -2.07508196 | 405.32399 | 0 | tip deflection, nominal stress |
| B | Rejected | 2.62508196 | -1.97508196 | 405.32399 | 0 | tip deflection, nominal stress |
| C | Rejected | 3.01884426 | -2.46884426 | 466.12259 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `9d446980330823a1b5d6ceade814ec2fe65adce01b650d290119ca19766e7624`
- C · `4fe6962ace50ff3ddd71a2e33ffc8b21acf8d7546699e45f67135906242b3319`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
