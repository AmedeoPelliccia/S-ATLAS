[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 668 · G1

`AMPEL360/LAYOUT-668`

A rejected · B rejected · C rejected

### G1 layout

`0011100101` from R01 to R10. Ribs present · R03, R04, R05, R08, R10. Mass **158.638 g**. Cost index **172.988**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.61199829 | -0.06199829 | 237.56711 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.61199829 | 0.03800171 | 237.56711 | 1 | nominal stress, access |
| C | Rejected | 0.70379803 | -0.15379803 | 273.20218 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `3dbf91af856976b48deb626d9cc49461b59994138a1dad2adb7185669d06c25d`
- C · `0e07948aa2a2ccdc17080c0ff02a58b811f30bc3d6da59c3277b1fc6e74705bd`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
