[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 516 · G1

`AMPEL360/LAYOUT-516`

A rejected · B rejected · C rejected

### G1 layout

`0010000001` from R01 to R10. Ribs present · R03, R10. Mass **146.814 g**. Cost index **128.302**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.88513809 | -1.33513809 | 396.12289 | 0 | tip deflection, nominal stress |
| B | Rejected | 1.88513809 | -1.23513809 | 396.12289 | 0 | tip deflection, nominal stress |
| C | Rejected | 2.16790881 | -1.61790881 | 455.54132 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `34bd35720080fd3cec6cd8a7d491e745edc7ce5a9da07944e8069e65f9a9b98c`
- C · `5d0669e2fb95a4bef5bf1c4130745e71511a5488712a2ca9db96a2d914c13bad`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
