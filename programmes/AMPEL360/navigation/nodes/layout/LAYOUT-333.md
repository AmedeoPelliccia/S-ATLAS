[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 333 · G1

`AMPEL360/LAYOUT-333`

A rejected · B rejected · C rejected

### G1 layout

`1011001010` from R01 to R10. Ribs present · R01, R03, R04, R07, R09. Mass **156.614 g**. Cost index **195.172**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.84626977 | -0.29626977 | 242.06014 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.84626977 | -0.19626977 | 242.06014 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.97321023 | -0.42321023 | 278.36916 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `c301a3fffceef67fc600d3f4ad1668c52c581018371cc977cf55640586d61fef`
- C · `22ebf1f1392801e291bdfbd37cf8dd9b36294db76d34762bafee2efacf3f10cd`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
