[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 455 · G1

`AMPEL360/LAYOUT-455`

A rejected · B rejected · C rejected

### G1 layout

`1110001110` from R01 to R10. Ribs present · R01, R02, R03, R07, R08, R09. Mass **160.949 g**. Cost index **209.490**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.79776680 | -0.24776680 | 248.26113 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.79776680 | -0.14776680 | 248.26113 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.91743182 | -0.36743182 | 285.50030 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `a8dd3558000eeaf16d0ac35b7fd263a079942341a40d29daf42f50f8902c48c0`
- C · `e6a312d63bb3dec049f113100e99bc19eb095f3141b7e4cf957ec1627044930e`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
