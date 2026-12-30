[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 800 · G1

`AMPEL360/LAYOUT-800`

A rejected · B rejected · C rejected

### G1 layout

`0000010011` from R01 to R10. Ribs present · R06, R09, R10. Mass **149.960 g**. Cost index **130.347**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.54729717 | -0.99729717 | 320.81619 | 0 | tip deflection, nominal stress |
| B | Rejected | 1.54729717 | -0.89729717 | 320.81619 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.77939174 | -1.22939174 | 368.93862 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `44c1a18d2a1bcebd0bd874dc6d75df7f19a5d3dc0cbe9370b1ba30c86103061e`
- C · `2c5a70a3aa1245874046240741e57ad9a56c3cd91d10f531a93f3c4775dc8361`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
