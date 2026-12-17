[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 952 · G1

`AMPEL360/LAYOUT-952`

A rejected · B rejected · C rejected

### G1 layout

`0001110111` from R01 to R10. Ribs present · R04, R05, R06, R08, R09, R10. Mass **161.785 g**. Cost index **177.533**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.57384931 | -0.02384931 | 247.64299 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.57384931 | 0.07615069 | 247.64299 | 0 | nominal stress |
| C | Rejected | 0.65992671 | -0.10992671 | 284.78944 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `d7e0188c3eef1889a2137f3478ce7739f0c93426f1f83d74176aaae8ab4c5ae6`
- C · `32d0d3477cfcd60f71a8656f401b9c94b963bec940d932b5866d740635cd7463`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
