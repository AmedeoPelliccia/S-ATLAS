[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 445 · G1

`AMPEL360/LAYOUT-445`

A rejected · B rejected · C rejected

### G1 layout

`1011110110` from R01 to R10. Ribs present · R01, R03, R04, R05, R06, R08, R09. Mass **165.435 g**. Cost index **226.906**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.44805423 | 0.10194577 | 98.38576 | 1 | access |
| B | Rejected | 0.44805423 | 0.20194577 | 98.38576 | 1 | access |
| C | Rejected | 0.51526236 | 0.03473764 | 113.14362 | 1 | access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `9120ab70c29e336266c8d95378f5bf913790637495644391be749ca83a17feaf`
- C · `fac07bf8e057115c44415fa028154f52b4f9e1ded34956723392eb6f7c82d68b`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
