[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 469 · G1

`AMPEL360/LAYOUT-469`

A rejected · B rejected · C rejected

### G1 layout

`1010101110` from R01 to R10. Ribs present · R01, R03, R05, R07, R08, R09. Mass **158.174 g**. Cost index **214.686**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.49371042 | 0.05628958 | 95.34232 | 1 | access |
| B | Rejected | 0.49371042 | 0.15628958 | 95.34232 | 1 | access |
| C | Rejected | 0.56776698 | -0.01776698 | 109.64367 | 1 | tip deflection, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `5b4a9041d6672ae84fce7ceb36a1bdea6501fc16b1fa993c65bceb967a9b2732`
- C · `55825808c4c4f38fcb2b8f0867ec8aae54508277c26af943e0c2063b7c10282a`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
