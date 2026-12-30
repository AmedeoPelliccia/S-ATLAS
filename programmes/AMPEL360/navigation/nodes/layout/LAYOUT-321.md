[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 321 · G1

`AMPEL360/LAYOUT-321`

A rejected · B rejected · C rejected

### G1 layout

`1000001010` from R01 to R10. Ribs present · R01, R07, R09. Mass **148.194 g**. Cost index **156.199**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.72351648 | -1.17351648 | 360.23209 | 0 | tip deflection, nominal stress |
| B | Rejected | 1.72351648 | -1.07351648 | 360.23209 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.98204395 | -1.43204395 | 414.26690 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `45149867de068fa1b706898d9f1b93bd139c9b0d9ae629ec82a1336d8eac51cd`
- C · `3d9720aa7c15ec359a055ad4695d4c9e4b525deeb43de23b692498a23da1fb1b`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
