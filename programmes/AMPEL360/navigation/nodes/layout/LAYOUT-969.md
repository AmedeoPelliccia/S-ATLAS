[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 969 · G1

`AMPEL360/LAYOUT-969`

A rejected · B rejected · C rejected

### G1 layout

`1001001111` from R01 to R10. Ribs present · R01, R04, R07, R08, R09, R10. Mass **160.544 g**. Cost index **192.727**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.76434375 | -0.21434375 | 236.10652 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.76434375 | -0.11434375 | 236.10652 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.87899532 | -0.32899532 | 271.52250 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `04ad800dbff3b9d00aff3eb3bc29149d737d3e483d4c944c4d5a5fa61ee6c0b1`
- C · `645dd872d57e6dd4552330ddbe5011079ec2f43add89a5cb9e680c53c6a8fd67`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
