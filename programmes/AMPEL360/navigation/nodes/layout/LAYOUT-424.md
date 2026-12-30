[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 424 · G1

`AMPEL360/LAYOUT-424`

A rejected · B rejected · C rejected

### G1 layout

`0001010110` from R01 to R10. Ribs present · R04, R06, R08, R09. Mass **155.648 g**. Cost index **139.544**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.64207314 | -0.09207314 | 246.90581 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.64207314 | 0.00792686 | 246.90581 | 0 | nominal stress |
| C | Rejected | 0.73838411 | -0.18838411 | 283.94168 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `a94041d9d5a30f070fc7e4419452c4f97fcaab20cfb17aeef7011c2d107bb65c`
- C · `1a05b45f50499ff82f014cf7f79121e412e2649ed8a45fb1a0d62be8b8767065`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
