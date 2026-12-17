[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 16 · G1

`AMPEL360/LAYOUT-16`

A rejected · B rejected · C rejected

### G1 layout

`0000100000` from R01 to R10. Ribs present · R05. Mass **143.001 g**. Cost index **119.823**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 2.60198950 | -2.05198950 | 445.72448 | 0 | tip deflection, nominal stress |
| B | Rejected | 2.60198950 | -1.95198950 | 445.72448 | 0 | tip deflection, nominal stress |
| C | Rejected | 2.99228792 | -2.44228792 | 512.58315 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `fc01087dd23957415bb95cf4d110f80b38a79cd6de190cd53fea736db1b2cc76`
- C · `997187ce2c869ab766ee8f049f35dc3749939132c379f6e9f6f920bbbcd8d4b7`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
