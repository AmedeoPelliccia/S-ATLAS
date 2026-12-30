[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 42 · G1

`AMPEL360/LAYOUT-42`

A rejected · B rejected · C rejected

### G1 layout

`0101010000` from R01 to R10. Ribs present · R02, R04, R06. Mass **155.413 g**. Cost index **127.892**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.87650991 | -1.32650991 | 449.72681 | 0 | tip deflection, nominal stress |
| B | Rejected | 1.87650991 | -1.22650991 | 449.72681 | 0 | tip deflection, nominal stress |
| C | Rejected | 2.15798639 | -1.60798639 | 517.18583 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `7706ff0f445eb0123f2ce7de9094f8eac15fca385a7944a544eee8ba7b71c9a7`
- C · `0967145363376d9521856e8cba1e62160b8afe31f92118ba89eafe3491f07700`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
