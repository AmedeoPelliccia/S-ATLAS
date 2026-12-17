[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 366 · G1

`AMPEL360/LAYOUT-366`

A rejected · B rejected · C rejected

### G1 layout

`0111011010` from R01 to R10. Ribs present · R02, R03, R04, R06, R07, R09. Mass **163.006 g**. Cost index **192.327**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.48810359 | 0.06189641 | 103.71271 | 1 | access |
| B | Rejected | 0.48810359 | 0.16189641 | 103.71271 | 1 | access |
| C | Rejected | 0.56131913 | -0.01131913 | 119.26962 | 1 | tip deflection, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `b43ed349620d0ff91e4145dfd33e5a9c7aebd8afc6a6486c6b92681a95e34488`
- C · `1c7a7230f80d198988932a6f4587711e8a38596ae685e91187c5afc2a1d67301`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
