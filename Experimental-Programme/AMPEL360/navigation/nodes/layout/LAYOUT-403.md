[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 403 · G1

`AMPEL360/LAYOUT-403`

A rejected · B rejected · C rejected

### G1 layout

`1100100110` from R01 to R10. Ribs present · R01, R02, R05, R08, R09. Mass **158.092 g**. Cost index **185.633**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.79232566 | -0.24232566 | 242.57394 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.79232566 | -0.14232566 | 242.57394 | 0 | tip deflection, nominal stress |
| C | Rejected | 0.91117451 | -0.36117451 | 278.96003 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `fc4286af2a23b62ff9acea970a46ff1c36f3561391995aee3a5e456bc8c1112a`
- C · `daab336b76959463271f6a5eb13a6e2781e0baffce822835fe59bba08d62e385`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
