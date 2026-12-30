[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 337 · G1

`AMPEL360/LAYOUT-337`

A rejected · B rejected · C rejected

### G1 layout

`1000101010` from R01 to R10. Ribs present · R01, R05, R07, R09. Mass **150.999 g**. Cost index **176.023**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.88966639 | -0.33966639 | 232.70424 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.88966639 | -0.23966639 | 232.70424 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.02311635 | -0.47311635 | 267.60988 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `bdfa6907bf03412deb8524997eae9076f364f7188e278440006727d836b1e7ff`
- C · `cd3604bdf92d09cf7e69491cf6b50a60a4ab99b06634a4c21b7e004e81dd5b9b`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
