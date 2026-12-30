[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 940 · G1

`AMPEL360/LAYOUT-940`

A rejected · B rejected · C rejected

### G1 layout

`0011010111` from R01 to R10. Ribs present · R03, R04, R06, R08, R09, R10. Mass **162.267 g**. Cost index **178.347**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.56850792 | -0.01850792 | 235.75036 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.56850792 | 0.08149208 | 235.75036 | 1 | nominal stress, access |
| C | Rejected | 0.65378410 | -0.10378410 | 271.11291 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `d34328dde7c92b3a5e697ef49a37288641b100bc065407bd9caefb4e3c58b0e0`
- C · `c0477fb1eb40b463f8394ce08e6cfd0af59322ceaaa043a25c6b22383c0623bc`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
