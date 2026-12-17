[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 489 · G1

`AMPEL360/LAYOUT-489`

A rejected · B rejected · C rejected

### G1 layout

`1001011110` from R01 to R10. Ribs present · R01, R04, R06, R07, R08, R09. Mass **161.718 g**. Cost index **191.490**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.47182760 | 0.07817240 | 94.82696 | 1 | access |
| B | Rejected | 0.47182760 | 0.17817240 | 94.82696 | 1 | access |
| C | Rejected | 0.54260174 | 0.00739826 | 109.05101 | 1 | access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `df59f3791ab74e5c448f31dbcfe8de06144d81d3f8f5ca469b4a75bca4710877`
- C · `410d83f740fdd610b8afd273a7f03c57466d36a6864452349852c8929b8ed1b0`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
