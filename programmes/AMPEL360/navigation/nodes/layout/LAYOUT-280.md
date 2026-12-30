[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 280 · G1

`AMPEL360/LAYOUT-280`

A rejected · B rejected · C rejected

### G1 layout

`0001100010` from R01 to R10. Ribs present · R04, R05, R09. Mass **150.062 g**. Cost index **144.914**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.05517689 | -0.50517689 | 248.45223 | 0 | tip deflection, nominal stress |
| B | Rejected | 1.05517689 | -0.40517689 | 248.45223 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.21345343 | -0.66345343 | 285.72007 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `a95ef2aaa9da595887b5d1377a724517f6d57b8dd9f3a9713634421b244f74b6`
- C · `97e5b02fd8720dde06bb1f851f06e9e647fa23c3d7a821e9171d4b7ae72d7644`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
