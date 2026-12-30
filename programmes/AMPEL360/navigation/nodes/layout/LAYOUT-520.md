[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 520 · G1

`AMPEL360/LAYOUT-520`

A rejected · B rejected · C rejected

### G1 layout

`0001000001` from R01 to R10. Ribs present · R04, R10. Mass **148.659 g**. Cost index **114.501**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.85581055 | -1.30581055 | 391.44135 | 0 | tip deflection, nominal stress |
| B | Rejected | 1.85581055 | -1.20581055 | 391.44135 | 0 | tip deflection, nominal stress |
| C | Rejected | 2.13418213 | -1.58418213 | 450.15755 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `b693ada7b5f951c75000ec8fe4ec651383370e14397a6b448d00124b3e04878e`
- C · `ec1f0d586ac78c1c5f3ade263e2356964a25f8600c184be9cd7f89d84fd8a5dd`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
