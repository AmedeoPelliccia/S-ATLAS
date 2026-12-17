[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 450 · G1

`AMPEL360/LAYOUT-450`

A rejected · B rejected · C rejected

### G1 layout

`0100001110` from R01 to R10. Ribs present · R02, R07, R08, R09. Mass **153.967 g**. Cost index **153.452**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.57901455 | -1.02901455 | 348.94774 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.57901455 | -0.92901455 | 348.94774 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.81586673 | -1.26586673 | 401.28991 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `eac41b689c10b65439f537f9ee2cd88c545d7d26fa3e4a52f631129adb4e952d`
- C · `2025c53919092baba95bf5bd22584e120d6e8e348603e74827c61db96fe04524`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
