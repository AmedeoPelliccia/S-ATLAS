[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 1009 · G1

`AMPEL360/LAYOUT-1009`

A rejected · B rejected · C rejected

### G1 layout

`1000111111` from R01 to R10. Ribs present · R01, R05, R06, R07, R08, R09, R10. Mass **162.722 g**. Cost index **217.642**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.73040310 | -0.18040310 | 242.68489 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.73040310 | -0.08040310 | 242.68489 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.83996357 | -0.28996357 | 279.08762 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `9feab42a1eeb87af8057796c23c8db2a8b17c5587741ed8afb1eb9466a9389b9`
- C · `24eb64dc6a04dc78ec2e46a34361121dcb446a8876d89021ad526cadcac714bc`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
