[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 79 · G1

`AMPEL360/LAYOUT-79`

A rejected · B rejected · C rejected

### G1 layout

`1111001000` from R01 to R10. Ribs present · R01, R02, R03, R04, R07. Mass **160.266 g**. Cost index **199.046**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.23275752 | -0.68275752 | 302.81681 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.23275752 | -0.58275752 | 302.81681 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.41767115 | -0.86767115 | 348.23933 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `50e66cb94e94eb58ec5ca209aa0ca2a152acc88285b99923469cbb2be837e39e`
- C · `6e3d0750cbd4c33578108f4f5a0882bf40daa553d3b9fa0bc65862f3f6bd966c`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
