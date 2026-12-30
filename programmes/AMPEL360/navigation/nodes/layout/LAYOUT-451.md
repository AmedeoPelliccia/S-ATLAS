[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 451 · G1

`AMPEL360/LAYOUT-451`

A rejected · B rejected · C rejected

### G1 layout

`1100001110` from R01 to R10. Ribs present · R01, R02, R07, R08, R09. Mass **157.662 g**. Cost index **183.853**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.52741032 | -0.97741032 | 342.05045 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.52741032 | -0.87741032 | 342.05045 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.75652186 | -1.20652186 | 393.35802 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `c9f2012664d88f10c641828f6997b359549d567c14f4f745df12758e91f20beb`
- C · `507d3ba25508bb398ea8a086024885ae0e009988e944fbe06a07e5ffe623fe42`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
