[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 499 · G1

`AMPEL360/LAYOUT-499`

A rejected · B rejected · C rejected

### G1 layout

`1100111110` from R01 to R10. Ribs present · R01, R02, R05, R06, R07, R08, R09. Mass **164.971 g**. Cost index **220.605**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.71113713 | -0.16113713 | 231.56497 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.71113713 | -0.06113713 | 231.56497 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.81780770 | -0.26780770 | 266.29972 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `3cd9db8546cce7e261e880446ea79801f7c2ad5124f671bf39042c74dda41610`
- C · `40ccba38aa7a037bfc0ea6cf377ab7e368ace979206ba52dd7336934e8a98137`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
