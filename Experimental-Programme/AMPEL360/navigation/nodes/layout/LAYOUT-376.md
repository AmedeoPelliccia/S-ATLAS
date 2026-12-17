[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 376 · G1

`AMPEL360/LAYOUT-376`

A rejected · B rejected · C rejected

### G1 layout

`0001111010` from R01 to R10. Ribs present · R04, R05, R06, R07, R09. Mass **156.942 g**. Cost index **175.886**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.62857734 | -0.07857734 | 247.39222 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.62857734 | 0.02142266 | 247.39222 | 0 | nominal stress |
| C | Rejected | 0.72286394 | -0.17286394 | 284.50105 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `883c46156463c975f762de3b7639446abfd27f92ef846e3885dcbc09b5da62f5`
- C · `0b71d4614eb2b1c80d1e875b3a6eeae239bbf58af6bc346e02b301e31d4daaec`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
