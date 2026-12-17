[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 781 · G1

`AMPEL360/LAYOUT-781`

A rejected · B rejected · C rejected

### G1 layout

`1011000011` from R01 to R10. Ribs present · R01, R03, R04, R09, R10. Mass **157.570 g**. Cost index **187.794**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.60716224 | -1.05716224 | 383.90485 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.60716224 | -0.95716224 | 383.90485 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.84823658 | -1.29823658 | 441.49057 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `c2cddd19b403c7817739989643f04a2af618bc0d85a4b87957699cc03ea010df`
- C · `118d9f0f41136c9c83672d73422e0b37ff611c0a8a4746629c931ab7cdf53583`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
