[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 452 · G1

`AMPEL360/LAYOUT-452`

A rejected · B rejected · C rejected

### G1 layout

`0010001110` from R01 to R10. Ribs present · R03, R07, R08, R09. Mass **151.674 g**. Cost index **165.961**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.92532508 | -0.37532508 | 244.18645 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.92532508 | -0.27532508 | 244.18645 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.06412385 | -0.51412385 | 280.81441 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `045c954ca315cf15f8b32e07436cc0c63610841fedd96232e77057cdddaa1c82`
- C · `0705e77432c77a85337efac09510c644283eb5fe4e7da70929ca03515fad5efb`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
