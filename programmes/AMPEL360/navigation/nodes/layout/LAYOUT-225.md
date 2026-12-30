[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 225 · G1

`AMPEL360/LAYOUT-225`

A rejected · B rejected · C rejected

### G1 layout

`1000011100` from R01 to R10. Ribs present · R01, R06, R07, R08. Mass **154.656 g**. Cost index **163.899**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.22287360 | -0.67287360 | 298.04253 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.22287360 | -0.57287360 | 298.04253 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.40630464 | -0.85630464 | 342.74891 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `4a4b4b502fb01c8148a4ae2deadfea3fd81c4b03a67b811e8b429d876b881fa2`
- C · `84d785215addfc2072826d9d0320d1759b909bca29b6d7dd1b0c6e45b49c0a3f`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
