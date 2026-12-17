[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 744 · G1

`AMPEL360/LAYOUT-744`

A rejected · B rejected · C rejected

### G1 layout

`0001011101` from R01 to R10. Ribs present · R04, R06, R07, R08, R10. Mass **159.425 g**. Cost index **154.500**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.61619380 | -0.06619380 | 246.70924 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.61619380 | 0.03380620 | 246.70924 | 1 | nominal stress, access |
| C | Rejected | 0.70862287 | -0.15862287 | 283.71563 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `82834f1c17b83031f8cb500b31c2a91e8125e1f8101cdef7a6e7e05ab7e35081`
- C · `d55c8979c683a07a168dea49b2a5552dd7e56ed8ea001fb0827abaddb9e3f18f`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
