[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 892 · G1

`AMPEL360/LAYOUT-892`

A rejected · B rejected · C rejected

### G1 layout

`0011111011` from R01 to R10. Ribs present · R03, R04, R05, R06, R07, R09, R10. Mass **163.561 g**. Cost index **217.188**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.54908778 | 0.00091222 | 236.91574 | 1 | nominal stress, access |
| B | Rejected | 0.54908778 | 0.10091222 | 236.91574 | 1 | nominal stress, access |
| C | Rejected | 0.63145095 | -0.08145095 | 272.45310 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `072656e72d7e33597489e80e37e0e663d9e9423387d59af6fb802dc383fd17b5`
- C · `05605d33bbdef3ab5cabe083424636785e1e377d8aa5563854040f4045be555b`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
