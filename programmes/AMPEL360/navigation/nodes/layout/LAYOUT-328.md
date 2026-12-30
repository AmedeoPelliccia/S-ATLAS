[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 328 · G1

`AMPEL360/LAYOUT-328`

A rejected · B rejected · C rejected

### G1 layout

`0001001010` from R01 to R10. Ribs present · R04, R07, R09. Mass **149.633 g**. Cost index **139.134**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.00019634 | -0.45019634 | 247.88694 | 0 | tip deflection, nominal stress |
| B | Rejected | 1.00019634 | -0.35019634 | 247.88694 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.15022580 | -0.60022580 | 285.06998 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `8cbf4ed7183188138f6d8d346f6aebe1eeb8c0a9c80bdf95db57b0fb767261b7`
- C · `c75abb2e1ee7364f40bc2758fcc8de116a8210542403005068e97e7b02632442`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
