[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 652 · G1

`AMPEL360/LAYOUT-652`

A rejected · B rejected · C rejected

### G1 layout

`0011000101` from R01 to R10. Ribs present · R03, R04, R08, R10. Mass **155.833 g**. Cost index **148.165**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.92045741 | -0.37045741 | 236.72173 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.92045741 | -0.27045741 | 236.72173 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.05852602 | -0.50852602 | 272.22999 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `b31d1a067612c2aeff472bf83885b674f9901aa669c2e99148f39dc03bcb371b`
- C · `65b6585c64f0019b8165756ae03501beb3ab6058e3d88681c12bd11931ffb3df`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
