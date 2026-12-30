[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 101 · G1

`AMPEL360/LAYOUT-101`

A rejected · B rejected · C rejected

### G1 layout

`1010011000` from R01 to R10. Ribs present · R01, R03, R06, R07. Mass **154.057 g**. Cost index **179.010**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.95859675 | -0.40859675 | 310.45184 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.95859675 | -0.30859675 | 310.45184 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.10238627 | -0.55238627 | 357.01962 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `444e6aefb0c2d7b5e076a080d8ed2859b0d6c40a586727758290e836250241d9`
- C · `c9d5051489d6f9e80d5eef20d0b234532a0333ec4e1d507e531bf81e3ba0839e`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
