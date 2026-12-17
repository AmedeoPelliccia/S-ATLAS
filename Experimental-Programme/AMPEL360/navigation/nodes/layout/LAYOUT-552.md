[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 552 · G1

`AMPEL360/LAYOUT-552`

A rejected · B rejected · C rejected

### G1 layout

`0001010001` from R01 to R10. Ribs present · R04, R06, R10. Mass **153.164 g**. Cost index **122.429**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.05668812 | -0.50668812 | 247.32169 | 0 | tip deflection, nominal stress |
| B | Rejected | 1.05668812 | -0.40668812 | 247.32169 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.21519134 | -0.66519134 | 284.41994 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `7b6604024abbbd3e6ecded042648d8a055144d4da56e7f18351ee070dc869a6c`
- C · `cadaa7034f821aa96bf1a151161ee7287f10996633cd9884a3dd580605d59398`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
