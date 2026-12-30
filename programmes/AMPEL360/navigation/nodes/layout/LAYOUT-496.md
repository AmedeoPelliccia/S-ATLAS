[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 496 · G1

`AMPEL360/LAYOUT-496`

A rejected · B rejected · C rejected

### G1 layout

`0000111110` from R01 to R10. Ribs present · R05, R06, R07, R08, R09. Mass **155.696 g**. Cost index **179.576**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.18072413 | -0.63072413 | 319.45647 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.18072413 | -0.53072413 | 319.45647 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.35783275 | -0.80783275 | 367.37494 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `cd4c3ae16143c87da3880230afd852f99ddf5b2da1219a144535c62afa615bd5`
- C · `08fc5b74f4b648231a91261327716e71b2fcb61be522c841f7c0431ec8b4d59c`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
