[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 707 · G1

`AMPEL360/LAYOUT-707`

A rejected · B rejected · C rejected

### G1 layout

`1100001101` from R01 to R10. Ribs present · R01, R02, R07, R08, R10. Mass **159.064 g**. Cost index **175.764**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.53682131 | -0.98682131 | 342.17128 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.53682131 | -0.88682131 | 342.17128 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.76734451 | -1.21734451 | 393.49697 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `43ee09ba7bd6938592647800305685761ed245f1c3386800897a3f152d43130c`
- C · `021278433aba5616f787e3b9ea4d5c34c55e09deb8664f7378afb9381b520726`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
