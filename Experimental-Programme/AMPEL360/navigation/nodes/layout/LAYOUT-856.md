[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 856 · G1

`AMPEL360/LAYOUT-856`

A rejected · B rejected · C rejected

### G1 layout

`0001101011` from R01 to R10. Ribs present · R04, R05, R07, R09, R10. Mass **155.769 g**. Cost index **173.123**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.61696695 | -0.06696695 | 247.12316 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.61696695 | 0.03303305 | 247.12316 | 0 | nominal stress |
| C | Rejected | 0.70951199 | -0.15951199 | 284.19163 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `45a98cc21ad0ab6eea3a012a5c4a5d8c40151da42a72733ac55a47ab53b6fa4e`
- C · `5a2d15c4eb1a6e3a7123e24e3e5b90e76aaeef9ddd8c1a0d6632932c96a042ec`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
