[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 215 · G1

`AMPEL360/LAYOUT-215`

A rejected · B rejected · C rejected

### G1 layout

`1110101100` from R01 to R10. Ribs present · R01, R02, R03, R05, R07, R08. Mass **161.825 g**. Cost index **216.060**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.86700089 | -0.31700089 | 296.38730 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.86700089 | -0.21700089 | 296.38730 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.99705103 | -0.44705103 | 340.84539 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `c86d260c75eaf13b0e2cbf004c614331c0970a413e5f9325f29bf69b52d5f077`
- C · `106c3aab898a20b32b75977a6c074e614c75b034f0a3be40ef8cbb94c466ba1b`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
