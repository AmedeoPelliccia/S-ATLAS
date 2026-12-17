[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 252 · G1

`AMPEL360/LAYOUT-252`

A rejected · B rejected · C rejected

### G1 layout

`0011111100` from R01 to R10. Ribs present · R03, R04, R05, R06, R07, R08. Mass **162.187 g**. Cost index **205.295**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.94323671 | -0.39323671 | 296.65114 | 2 | tip deflection, nominal stress, access |
| B | Rejected | 0.94323671 | -0.29323671 | 296.65114 | 2 | tip deflection, nominal stress, access |
| C | Rejected | 1.08472221 | -0.53472221 | 341.14881 | 2 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `ffb6f844ed42f87cda2d12f72f69efebdf680a844b187414457710b42015e130`
- C · `3adbb42d7bb62c826e84fb4f71d5e093b2f7a2fb21b7c548a793caf7e87dc644`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
