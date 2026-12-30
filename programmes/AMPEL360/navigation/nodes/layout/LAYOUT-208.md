[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 208 · G1

`AMPEL360/LAYOUT-208`

A rejected · B rejected · C rejected

### G1 layout

`0000101100` from R01 to R10. Ribs present · R05, R07, R08. Mass **149.262 g**. Cost index **149.394**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.67213523 | -1.12213523 | 320.56485 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.67213523 | -1.02213523 | 320.56485 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.92295551 | -1.37295551 | 368.64957 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `771f7374128eb0d4c3ab8e7197386ca7f80b41757ea9198a043c1132af254285`
- C · `d4c6c10fb62bf66685d35fae0c9d5b2a8b4ebe889979623e7c76f66ecd974f35`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
