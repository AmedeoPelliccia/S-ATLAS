[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 977 · G1

`AMPEL360/LAYOUT-977`

A rejected · B rejected · C rejected

### G1 layout

`1000101111` from R01 to R10. Ribs present · R01, R05, R07, R08, R09, R10. Mass **158.217 g**. Cost index **203.214**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.79808815 | -0.24808815 | 232.67043 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.79808815 | -0.14808815 | 232.67043 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.91780138 | -0.36780138 | 267.57100 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `eec05cbebabcb79cf6390fe66d5a22bb3a014190096753c6afc83d7b0db6ee4b`
- C · `ba626ec8ae6ddaf66b04aa0bf8669bdb4bf10bbfa439a34c1163f5e5492dace2`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
