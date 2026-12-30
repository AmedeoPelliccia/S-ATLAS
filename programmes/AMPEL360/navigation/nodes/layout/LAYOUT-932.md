[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 932 · G1

`AMPEL360/LAYOUT-932`

A rejected · B rejected · C rejected

### G1 layout

`0010010111` from R01 to R10. Ribs present · R03, R06, R08, R09, R10. Mass **157.134 g**. Cost index **165.010**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.60930682 | -0.05930682 | 249.88422 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.60930682 | 0.04069318 | 249.88422 | 0 | nominal stress |
| C | Rejected | 0.70070284 | -0.15070284 | 287.36685 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `567379f89af88534228465dac7175a892b3a45afc45087a230d8b47adcf09eef`
- C · `9347e3b07498589431d74665f169e2cb70a38474063f6d603d58be9ed789ec2b`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
