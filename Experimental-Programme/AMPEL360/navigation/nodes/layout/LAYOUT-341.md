[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 341 · G1

`AMPEL360/LAYOUT-341`

A rejected · B on the front · C rejected

### G1 layout

`1010101010` from R01 to R10. Ribs present · R01, R03, R05, R07, R09. Mass **154.287 g**. Cost index **199.160**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.55578939 | -0.00578939 | 103.04595 | 0 | tip deflection |
| B | On the front | 0.55578939 | 0.09421061 | 103.04595 | 0 | — |
| C | Rejected | 0.63915780 | -0.08915780 | 118.50284 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `119a7a88c7a68b0159952445bea21fe1bb11ec0a55f53ce37d73331afa6f04da`
- C · `02c9e4805b870f49a16cafefb7b5791696d3517b5ce03c9c1ebf1d48074113f1`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`

## Incoming relationships

- [Scenario B · Higher deflection limit](../scenario/SCENARIO-B.md) → includes on the front → This node · `SCENARIO-B`
- [341 · Revisiting a decision when the limit changes](../review/REVIEW-341.md) → reassesses → This node · `REVIEW-341`
- [AGES · Reassessing the support](../doc/AGES-CASE.md) → illustrates reassessment of → This node · `AGES-CASE`
