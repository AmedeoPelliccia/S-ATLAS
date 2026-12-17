[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 608 · G1

`AMPEL360/LAYOUT-608`

A rejected · B rejected · C rejected

### G1 layout

`0000011001` from R01 to R10. Ribs present · R06, R07, R10. Mass **150.406 g**. Cost index **134.637**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.27119392 | -0.72119392 | 322.49964 | 0 | tip deflection, nominal stress |
| B | Rejected | 1.27119392 | -0.62119392 | 322.49964 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.46187301 | -0.91187301 | 370.87459 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `ed3a70c2303b052ac483f004989accbd98e5019be4ef91ee3011be87d7b42777`
- C · `dd2affa93bedae016f519fd21331be91fcecc438b27376ddc107b6f70dfc0d25`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
