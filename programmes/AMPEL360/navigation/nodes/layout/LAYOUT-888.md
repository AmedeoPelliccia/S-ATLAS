[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 888 · G1

`AMPEL360/LAYOUT-888`

A rejected · B rejected · C rejected

### G1 layout

`0001111011` from R01 to R10. Ribs present · R04, R05, R06, R07, R09, R10. Mass **160.273 g**. Cost index **187.551**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.58521511 | -0.03521511 | 247.37843 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.58521511 | 0.06478489 | 247.37843 | 0 | nominal stress |
| C | Rejected | 0.67299738 | -0.12299738 | 284.48519 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `fb973e7077ebc3b3fca6a4f66e28872f13a7f6855ad34f24f5e49d62573e46e7`
- C · `7e92b6666deeb1b2d7e9f165be993c02bb6e15ddff256fed50803c1c980888fa`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
