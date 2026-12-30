[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 62 · G1

`AMPEL360/LAYOUT-62`

A rejected · B rejected · C rejected

### G1 layout

`0111110000` from R01 to R10. Ribs present · R02, R03, R04, R05, R06. Mass **161.506 g**. Cost index **186.352**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.77658030 | -1.22658030 | 443.09421 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.77658030 | -1.12658030 | 443.09421 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 2.04306734 | -1.49306734 | 509.55835 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `208f81db7bbae71369cabc69bc67a156cf859929f83b3af3518fe99b6b3d5536`
- C · `442302d022e5e2de0abaa92155fc60e2d64ecb52f30954228e09d3ef4bc97a72`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
