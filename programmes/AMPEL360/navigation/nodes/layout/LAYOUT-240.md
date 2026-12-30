[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 240 · G1

`AMPEL360/LAYOUT-240`

A rejected · B rejected · C rejected

### G1 layout

`0000111100` from R01 to R10. Ribs present · R05, R06, R07, R08. Mass **153.767 g**. Cost index **163.822**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.59852824 | -1.04852824 | 319.94301 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.59852824 | -0.94852824 | 319.94301 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.83830748 | -1.28830748 | 367.93447 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `cc2655b5c2be5648870ebbeb415f4e7ab8d15b3ed6544f24ced29f4e05c2a05d`
- C · `699c674d3580087fe55450bb17f72a394e144c835f87696dccdab7d5397f784b`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
