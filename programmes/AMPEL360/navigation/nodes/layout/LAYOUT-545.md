[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 545 · G1

`AMPEL360/LAYOUT-545`

A rejected · B rejected · C rejected

### G1 layout

`1000010001` from R01 to R10. Ribs present · R01, R06, R10. Mass **151.725 g**. Cost index **139.495**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.20816307 | -0.65816307 | 253.59480 | 0 | tip deflection, nominal stress |
| B | Rejected | 1.20816307 | -0.55816307 | 253.59480 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.38938753 | -0.83938753 | 291.63401 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `a68daebc81383243c50637a2b688697dd53bb42ad1f0e345db6fdda9dec7f40c`
- C · `656a65ecbd69ea5873704323cbd5cfb05594a7b15f6ddab2348c3959d78537fb`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
