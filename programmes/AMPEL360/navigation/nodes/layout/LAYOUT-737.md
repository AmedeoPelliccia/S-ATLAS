[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 737 · G1

`AMPEL360/LAYOUT-737`

A rejected · B rejected · C rejected

### G1 layout

`1000011101` from R01 to R10. Ribs present · R01, R06, R07, R08, R10. Mass **157.987 g**. Cost index **171.565**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.82123648 | -0.27123648 | 243.95667 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.82123648 | -0.17123648 | 243.95667 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.94442195 | -0.39442195 | 280.55017 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `c2337ab0d6109d01c1e11ad3c8d44621544b18e599afc5802c22eea8398c8c50`
- C · `3a803cac30b544536a94a14f89205b8e63dec48cbc70c2109c7c195712a26fc1`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
