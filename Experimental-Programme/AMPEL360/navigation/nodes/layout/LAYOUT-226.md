[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 226 · G1

`AMPEL360/LAYOUT-226`

A rejected · B rejected · C rejected

### G1 layout

`0100011100` from R01 to R10. Ribs present · R02, R06, R07, R08. Mass **156.543 g**. Cost index **148.126**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.20853737 | -0.65853737 | 298.00177 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.20853737 | -0.55853737 | 298.00177 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.38981797 | -0.83981797 | 342.70204 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `6e716fab41c104e2bb60ca91dda77dd50d1cea3779728d2eacab150ca34c74be`
- C · `ca74023e952cb0529158fd55eb81cb1f6b13d99c85db473fe75d7e9e0884ee5b`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
