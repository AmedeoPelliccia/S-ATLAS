[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 664 · G1

`AMPEL360/LAYOUT-664`

A rejected · B rejected · C rejected

### G1 layout

`0001100101` from R01 to R10. Ribs present · R04, R05, R08, R10. Mass **155.351 g**. Cost index **145.851**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.64284428 | -0.09284428 | 247.43882 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.64284428 | 0.00715572 | 247.43882 | 0 | nominal stress |
| C | Rejected | 0.73927093 | -0.18927093 | 284.55465 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `538826f61f7172ab6f0acf60803a3a5c4228d25d1a5472e4d73eb4e8facbef70`
- C · `77d647176ccab7658c2fa4a9829b1af85626c87e801742a852f77503a87fe1a2`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
