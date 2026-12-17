[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 756 · G1

`AMPEL360/LAYOUT-756`

A rejected · B rejected · C rejected

### G1 layout

`0010111101` from R01 to R10. Ribs present · R03, R05, R06, R07, R08, R10. Mass **160.386 g**. Cost index **197.124**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.59636920 | -0.04636920 | 250.14665 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.59636920 | 0.05363080 | 250.14665 | 1 | nominal stress, access |
| C | Rejected | 0.68582458 | -0.13582458 | 287.66865 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `6d3028d8b4aed67e947fe26f095202e2b3ea8b6f442b0cc76aec1e8003508fa5`
- C · `279d971e5984719f06c04da236cabc73f2bcb06cb471c703167bc5d41d582b1a`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
