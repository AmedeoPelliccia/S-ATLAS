[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 188 · G1

`AMPEL360/LAYOUT-188`

A rejected · B rejected · C rejected

### G1 layout

`0011110100` from R01 to R10. Ribs present · R03, R04, R05, R06, R08. Mass **159.812 g**. Cost index **182.251**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.00728008 | -0.45728008 | 306.51603 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.00728008 | -0.35728008 | 306.51603 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.15837209 | -0.60837209 | 352.49343 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `db72644bc8248a593bdb1e23d410e0d5f0eceb4d4318d6ef19fb4ed904ed49bf`
- C · `e492a22442ea927b82e0386732ab4c20f2aad489883fc9e1bba0ef2f28db020d`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
