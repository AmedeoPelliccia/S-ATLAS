[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 1011 · G1

`AMPEL360/LAYOUT-1011`

A rejected · B rejected · C rejected

### G1 layout

`1100111111` from R01 to R10. Ribs present · R01, R02, R05, R06, R07, R08, R09, R10. Mass **168.303 g**. Cost index **232.270**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.67788713 | -0.12788713 | 231.30068 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.67788713 | -0.02788713 | 231.30068 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.77957020 | -0.22957020 | 265.99579 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `5bb76c00b306bbd876d6ecdd8dced6917afed7d2e168478311e1fc9324c98ff9`
- C · `a4541a3b5d2901e234e256a96ac1ed522a80ca88815346374cff8f9e3dae0bf6`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
