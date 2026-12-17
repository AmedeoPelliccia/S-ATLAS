[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 173 · G1

`AMPEL360/LAYOUT-173`

A rejected · B rejected · C rejected

### G1 layout

`1011010100` from R01 to R10. Ribs present · R01, R03, R04, R06, R08. Mass **160.701 g**. Cost index **182.329**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.91880736 | -0.36880736 | 306.29111 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.91880736 | -0.26880736 | 306.29111 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.05662847 | -0.50662847 | 352.23477 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `a198ace64506da8df3a4111499efe7193e364797e994e52158d6f54737310016`
- C · `80a0df7f081f092122125cbc36b0d531b1fe3dcba9f6fd8b0ae12ed48b94620d`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
