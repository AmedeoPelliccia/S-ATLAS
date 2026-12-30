[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 758 · G1

`AMPEL360/LAYOUT-758`

A rejected · B rejected · C rejected

### G1 layout

`0110111101` from R01 to R10. Ribs present · R02, R03, R05, R06, R07, R08, R10. Mass **165.967 g**. Cost index **210.251**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.44952748 | 0.10047252 | 85.92055 | 1 | access |
| B | Rejected | 0.44952748 | 0.20047252 | 85.92055 | 1 | access |
| C | Rejected | 0.51695660 | 0.03304340 | 98.80863 | 1 | access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `87aa0b40462803babb70c8e32f570e5c56a69afe3aeb38c9a4aee78bbd50655e`
- C · `a4e34c6b1f9ce833cb5b57de4552cbe651abc12dec7b5f9de00306110512cee4`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
