[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 860 · G1

`AMPEL360/LAYOUT-860`

A rejected · B rejected · C rejected

### G1 layout

`0011101011` from R01 to R10. Ribs present · R03, R04, R05, R07, R09, R10. Mass **159.057 g**. Cost index **200.260**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.58630199 | -0.03630199 | 237.28068 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.58630199 | 0.06369801 | 237.28068 | 1 | nominal stress, access |
| C | Rejected | 0.67424729 | -0.12424729 | 272.87278 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `74c14b09a4b5e9662b5a057a2da8b14adc8e3c3f8f322af0f59d698996c4eb61`
- C · `77d3385ba087db6a60d521369a48f73b9a73af595e626582813feb61becba6ca`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
