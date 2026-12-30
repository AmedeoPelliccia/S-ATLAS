[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 255 · G1

`AMPEL360/LAYOUT-255`

A rejected · B rejected · C rejected

### G1 layout

`1111111100` from R01 to R10. Ribs present · R01, R02, R03, R04, R05, R06, R07, R08. Mass **171.462 g**. Cost index **251.324**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.80783476 | -0.25783476 | 296.89738 | 2 | tip deflection, nominal stress, access |
| B | Rejected | 0.80783476 | -0.15783476 | 296.89738 | 2 | tip deflection, nominal stress, access |
| C | Rejected | 0.92900997 | -0.37900997 | 341.43199 | 2 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `6cb0555a821f393317f46ab502f49d355b050592808a9a5645c9475d9dd05898`
- C · `df7554835e83acdd530d40d6a11dae7d74ac51846369e23664a3d09eb57e6d3b`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
