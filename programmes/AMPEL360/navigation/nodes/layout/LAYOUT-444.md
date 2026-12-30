[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 444 · G1

`AMPEL360/LAYOUT-444`

A rejected · B rejected · C rejected

### G1 layout

`0011110110` from R01 to R10. Ribs present · R03, R04, R05, R06, R08, R09. Mass **161.741 g**. Cost index **198.005**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.56795469 | -0.01795469 | 237.30086 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.56795469 | 0.08204531 | 237.30086 | 1 | nominal stress, access |
| C | Rejected | 0.65314790 | -0.10314790 | 272.89599 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `0f4d93ac9f1283ce830953d423a398bacb85ecee61b039ed185c884d3b0dae08`
- C · `e409d280abd776799c681cf387c3e5c8f14afaad7fd1860565a1d965dd78dab1`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
