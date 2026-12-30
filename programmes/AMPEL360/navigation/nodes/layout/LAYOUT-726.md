[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 726 · G1

`AMPEL360/LAYOUT-726`

A rejected · B rejected · C rejected

### G1 layout

`0110101101` from R01 to R10. Ribs present · R02, R03, R05, R07, R08, R10. Mass **161.462 g**. Cost index **193.323**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.48824163 | 0.06175837 | 85.47437 | 1 | access |
| B | Rejected | 0.48824163 | 0.16175837 | 85.47437 | 1 | access |
| C | Rejected | 0.56147787 | -0.01147787 | 98.29553 | 1 | tip deflection, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `703507724ab200342b5933a97d86ec10beb1f3deadc316fc93d0e5df7f65e554`
- C · `51a67340fdb180ce34e1ada827f4b519e1b24f5205892ee803d32fa5764e02a8`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
