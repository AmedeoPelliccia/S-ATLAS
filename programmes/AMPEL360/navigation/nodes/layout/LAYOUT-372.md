[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 372 · G1

`AMPEL360/LAYOUT-372`

A rejected · B rejected · C rejected

### G1 layout

`0010111010` from R01 to R10. Ribs present · R03, R05, R06, R07, R09. Mass **155.097 g**. Cost index **189.686**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.63666590 | -0.08666590 | 250.43594 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.63666590 | 0.01333410 | 250.43594 | 0 | nominal stress |
| C | Rejected | 0.73216579 | -0.18216579 | 288.00133 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `e1f4dcb3614506669323b5d9d0a1545a3ff137b398f9d4c41bbfdf785d9339f2`
- C · `1a197d699ab6db9d962ccb1b67f531123ab8ed0f5119b26a2ae06acb3f882f65`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
