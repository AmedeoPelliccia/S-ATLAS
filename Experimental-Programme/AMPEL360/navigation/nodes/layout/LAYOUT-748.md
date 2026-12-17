[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 748 · G1

`AMPEL360/LAYOUT-748`

A rejected · B rejected · C rejected

### G1 layout

`0011011101` from R01 to R10. Ribs present · R03, R04, R06, R07, R08, R10. Mass **162.713 g**. Cost index **184.137**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.57160402 | -0.02160402 | 235.70598 | 2 | tip deflection, nominal stress, access |
| B | Rejected | 0.57160402 | 0.07839598 | 235.70598 | 2 | nominal stress, access |
| C | Rejected | 0.65734463 | -0.10734463 | 271.06188 | 2 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `98ff7c0bb0e42720b084be4629110300c3b32447e6af2dd2d053313a2108238b`
- C · `a4fa54b90edfb93ce415948cc8f0cc9f7c6b60b9f923923a93bce1154d7da96d`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
