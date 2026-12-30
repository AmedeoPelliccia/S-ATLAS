[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 948 · G1

`AMPEL360/LAYOUT-948`

A rejected · B rejected · C rejected

### G1 layout

`0010110111` from R01 to R10. Ribs present · R03, R05, R06, R08, R09, R10. Mass **159.940 g**. Cost index **191.334**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.58512147 | -0.03512147 | 250.10145 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.58512147 | 0.06487853 | 250.10145 | 0 | nominal stress |
| C | Rejected | 0.67288969 | -0.12288969 | 287.61667 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `efc4d520080726be678a1635291d6ebf770228c6403b064ad48b7e77820086e5`
- C · `f5a654fbe80304426ebf24108e87ca398de65f169bbe77df3ec77f449f7cadd5`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
