[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 304 · G1

`AMPEL360/LAYOUT-304`

A rejected · B rejected · C rejected

### G1 layout

`0000110010` from R01 to R10. Ribs present · R05, R06, R09. Mass **149.434 g**. Cost index **145.005**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.52749029 | -0.97749029 | 317.01099 | 0 | tip deflection, nominal stress |
| B | Rejected | 1.52749029 | -0.87749029 | 317.01099 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.75661383 | -1.20661383 | 364.56264 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `4af0cf32254fa27eea68d82e81b6a9bd70a7f6a20a94f51dedf7594be5101d4c`
- C · `0cc1e812f2273ccfd7f185856150df50b9874c536f975efeaf956e2c43c0270f`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
