[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 123 · G1

`AMPEL360/LAYOUT-123`

A rejected · B rejected · C rejected

### G1 layout

`1101111000` from R01 to R10. Ribs present · R01, R02, R04, R05, R06, R07. Mass **164.288 g**. Cost index **206.160**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.91985780 | -0.36985780 | 311.08856 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.91985780 | -0.26985780 | 311.08856 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.05783647 | -0.50783647 | 357.75185 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `960c9668093e8d314b3577716fa7143262677b5c7fe986abdcc8b87872e71a33`
- C · `afc0fb4f775c64f18d092081cd503fdd29fc76f96316a20e42e9d24fb95fbab0`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
