[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 502 · G1

`AMPEL360/LAYOUT-502`

A rejected · B rejected · C rejected

### G1 layout

`0110111110` from R01 to R10. Ribs present · R02, R03, R05, R06, R07, R08, R09. Mass **164.565 g**. Cost index **218.340**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.44111965 | 0.10888035 | 95.15030 | 1 | access |
| B | Rejected | 0.44111965 | 0.20888035 | 95.15030 | 1 | access |
| C | Rejected | 0.50728760 | 0.04271240 | 109.42285 | 1 | access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `3b4492ce5014f32ba218640f32780169c23818269c51a56431f091b09c68a9ba`
- C · `7bde81fe7f2216c6af10bc82a57165c8dcbf28895b0acbd71a083da6c9a1597b`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
