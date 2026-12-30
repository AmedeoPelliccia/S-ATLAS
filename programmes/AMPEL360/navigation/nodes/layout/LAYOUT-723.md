[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 723 · G1

`AMPEL360/LAYOUT-723`

A rejected · B rejected · C rejected

### G1 layout

`1100101101` from R01 to R10. Ribs present · R01, R02, R05, R07, R08, R10. Mass **161.869 g**. Cost index **198.088**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.78505787 | -0.23505787 | 242.66707 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.78505787 | -0.13505787 | 242.66707 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.90281655 | -0.35281655 | 279.06713 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `e2093ababd5aff811242964f0587f099547eb642c5e28774cae8d55d9941ad82`
- C · `721d76d8891c5581864a2320bb20c7d33684618081f5c38918e52d21b9465904`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
