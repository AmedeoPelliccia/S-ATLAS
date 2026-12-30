[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 1004 · G1

`AMPEL360/LAYOUT-1004`

A rejected · B rejected · C rejected

### G1 layout

`0011011111` from R01 to R10. Ribs present · R03, R04, R06, R07, R08, R09, R10. Mass **164.642 g**. Cost index **203.891**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.53157548 | 0.01842452 | 235.72071 | 2 | nominal stress, access |
| B | Rejected | 0.53157548 | 0.11842452 | 235.72071 | 2 | nominal stress, access |
| C | Rejected | 0.61131180 | -0.06131180 | 271.07882 | 2 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `3d276e14ae8771ff3137983ef2aee275ee2c1be81ff0feabc9b615d9e5354c77`
- C · `f398a1e31b3a2f422cec4da7f6a8620a528fd22a5fd2dc3a06b47f1267df6267`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
