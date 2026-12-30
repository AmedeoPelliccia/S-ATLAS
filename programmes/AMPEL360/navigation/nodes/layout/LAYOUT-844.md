[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 844 · G1

`AMPEL360/LAYOUT-844`

A rejected · B rejected · C rejected

### G1 layout

`0011001011` from R01 to R10. Ribs present · R03, R04, R07, R09, R10. Mass **156.251 g**. Cost index **177.936**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.89571816 | -0.34571816 | 246.70126 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.89571816 | -0.24571816 | 246.70126 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.03007589 | -0.48007589 | 283.70645 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `357ee84459fdae0bf0b3b5e04bca1eb58fa63514276d594ffe3275fb7fe400c5`
- C · `c357abf512a3d3f9b25fc2467129ad50889397836baff9a749407beb98e783c9`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
