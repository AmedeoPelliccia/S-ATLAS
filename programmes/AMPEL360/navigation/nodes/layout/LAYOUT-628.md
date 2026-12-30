[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 628 · G1

`AMPEL360/LAYOUT-628`

A rejected · B rejected · C rejected

### G1 layout

`0010111001` from R01 to R10. Ribs present · R03, R05, R06, R07, R10. Mass **156.499 g**. Cost index **184.098**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.63040291 | -0.08040291 | 250.46585 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.63040291 | 0.01959709 | 250.46585 | 0 | nominal stress |
| C | Rejected | 0.72496335 | -0.17496335 | 288.03572 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `8cdfd91c9cbc464c945fff625073ddf95409ba2c88e6a57fa610175cc50f7abe`
- C · `46aed5f13f84224ccfa0ffeabe17f63c1f99c19b0e69f1c4155b2b6ae087b214`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
