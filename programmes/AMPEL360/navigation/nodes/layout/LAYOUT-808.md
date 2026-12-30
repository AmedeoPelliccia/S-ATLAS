[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 808 · G1

`AMPEL360/LAYOUT-808`

A rejected · B rejected · C rejected

### G1 layout

`0001010011` from R01 to R10. Ribs present · R04, R06, R09, R10. Mass **155.093 g**. Cost index **139.683**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.97990810 | -0.42990810 | 247.35165 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.97990810 | -0.32990810 | 247.35165 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.12689432 | -0.57689432 | 284.45439 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `a1cd2a1b03ba5cd541dadca2cc675752568cd07e9c8e7f27f5218447a519520b`
- C · `5449672f9533ded57e5c93e4fd6cbba8da49ecb37c90f68e0b7b74f6ce8bd827`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
