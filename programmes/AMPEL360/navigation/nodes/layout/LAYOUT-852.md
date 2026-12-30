[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 852 · G1

`AMPEL360/LAYOUT-852`

A rejected · B rejected · C rejected

### G1 layout

`0010101011` from R01 to R10. Ribs present · R03, R05, R07, R09, R10. Mass **153.924 g**. Cost index **184.424**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.64365453 | -0.09365453 | 249.45720 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.64365453 | 0.00634547 | 249.45720 | 0 | nominal stress |
| C | Rejected | 0.74020271 | -0.19020271 | 286.87578 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `925d15e814309a19c75557d70d3d1b968df6dca472bff3d048a1d635c3cdcdae`
- C · `f7086a5630a858afccda4b73a6d2f580ede9ffcb1edb8383ee607192d0a94d42`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
