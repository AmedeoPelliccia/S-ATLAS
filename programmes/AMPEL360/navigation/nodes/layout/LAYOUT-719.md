[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 719 · G1

`AMPEL360/LAYOUT-719`

A rejected · B rejected · C rejected

### G1 layout

`1111001101` from R01 to R10. Ribs present · R01, R02, R03, R04, R07, R08, R10. Mass **167.484 g**. Cost index **217.238**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.74684412 | -0.19684412 | 233.17504 | 2 | tip deflection, nominal stress, access |
| B | Rejected | 0.74684412 | -0.09684412 | 233.17504 | 2 | tip deflection, nominal stress, access |
| C | Rejected | 0.85887074 | -0.30887074 | 268.15130 | 2 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `6d5fafee781f518a33e7fa1143b81cb53860fbbbae8ffd9505b3f1cd957b1f3f`
- C · `67595ef2d4ddfc64b2b48993451c1b5cdd286e6fb0b823d6e342c2befd039749`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
