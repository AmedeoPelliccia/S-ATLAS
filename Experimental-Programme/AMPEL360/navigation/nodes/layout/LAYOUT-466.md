[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 466 · G1

`AMPEL360/LAYOUT-466`

A rejected · B rejected · C rejected

### G1 layout

`0100101110` from R01 to R10. Ribs present · R02, R05, R07, R08, R09. Mass **156.773 g**. Cost index **175.775**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.81276604 | -0.26276604 | 246.05820 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.81276604 | -0.16276604 | 246.05820 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.93468095 | -0.38468095 | 282.96693 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `c26a2c7bfadc5a5d5a8484b2849709f5de780a1816441bc92f0f5b5cead0596b`
- C · `c93350b49d2e3a807db30b3673d6d9003629523f5e1b7ad8209a2051fbc11d11`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
