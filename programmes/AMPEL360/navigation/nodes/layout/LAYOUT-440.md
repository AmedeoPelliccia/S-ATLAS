[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 440 · G1

`AMPEL360/LAYOUT-440`

A rejected · B rejected · C rejected

### G1 layout

`0001110110` from R01 to R10. Ribs present · R04, R05, R06, R08, R09. Mass **158.453 g**. Cost index **168.368**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.60295208 | -0.05295208 | 247.65350 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.60295208 | 0.04704792 | 247.65350 | 0 | nominal stress |
| C | Rejected | 0.69339489 | -0.14339489 | 284.80152 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `dcb15dbd59c24d041bdec8a9f58b85f0cb86040a815e8f68944e7fd39001a14a`
- C · `b5d62bacc556802977ad315261400fce642d672994c31df9277fee5b661bb01a`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
