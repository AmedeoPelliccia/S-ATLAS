[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 456 · G1

`AMPEL360/LAYOUT-456`

A rejected · B rejected · C rejected

### G1 layout

`0001001110` from R01 to R10. Ribs present · R04, R07, R08, R09. Mass **153.519 g**. Cost index **152.160**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.90442282 | -0.35442282 | 241.85603 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.90442282 | -0.25442282 | 241.85603 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.04008625 | -0.49008625 | 278.13444 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `2e5b4e6d6dc1aa11e4f2fed57d7f8bcb3fb1180f46064fb26c7860f870e6299a`
- C · `4f2b6b9857f7d90ea1ac51dce9d5ef66b3d41d7ac651dcb084f6fe3c918dd7dd`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
