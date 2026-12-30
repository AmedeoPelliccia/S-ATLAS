[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 517 · G1

`AMPEL360/LAYOUT-517`

A rejected · B rejected · C rejected

### G1 layout

`1010000001` from R01 to R10. Ribs present · R01, R03, R10. Mass **150.508 g**. Cost index **154.704**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.79059260 | -1.24059260 | 399.41232 | 0 | tip deflection, nominal stress |
| B | Rejected | 1.79059260 | -1.14059260 | 399.41232 | 0 | tip deflection, nominal stress |
| C | Rejected | 2.05918149 | -1.50918149 | 459.32417 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `f831b04c772e04eda9b83505341150a15792eb616a1372cdc1c212c922f8befd`
- C · `af599f81191882f31eb0785147e215b2155a98ea2eb5130e1bfd3131ef297bae`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
