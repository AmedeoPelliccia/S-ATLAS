[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 504 · G1

`AMPEL360/LAYOUT-504`

A rejected · B rejected · C rejected

### G1 layout

`0001111110` from R01 to R10. Ribs present · R04, R05, R06, R07, R08, R09. Mass **160.829 g**. Cost index **191.412**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.57771900 | -0.02771900 | 247.45417 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.57771900 | 0.07228100 | 247.45417 | 1 | nominal stress, access |
| C | Rejected | 0.66437686 | -0.11437686 | 284.57229 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `8246fc33f97b8b1bf79a44e3422348f469f6862d43829afd1dae2d8fd3134af1`
- C · `f1f6d904801d443f1cb5215b262bf883b3e70fb4ba4b79f0a8a2576b78b06496`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
