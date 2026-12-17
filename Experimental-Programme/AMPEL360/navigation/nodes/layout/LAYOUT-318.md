[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 318 · G1

`AMPEL360/LAYOUT-318`

A rejected · B rejected · C rejected

### G1 layout

`0111110010` from R01 to R10. Ribs present · R02, R03, R04, R05, R06, R09. Mass **163.436 g**. Cost index **199.606**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.83149594 | -0.28149594 | 241.35329 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.83149594 | -0.18149594 | 241.35329 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.95622034 | -0.40622034 | 277.55628 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `21a89d1d87a5b18f286fcdebbe4256e07a559824b1057d2586596e07dda933d2`
- C · `77509b17a8e30d848950337f6df76141a49814a5c5cf7177b04617367524837c`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
