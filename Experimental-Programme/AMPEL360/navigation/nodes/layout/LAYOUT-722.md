[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 722 · G1

`AMPEL360/LAYOUT-722`

A rejected · B rejected · C rejected

### G1 layout

`0100101101` from R01 to R10. Ribs present · R02, R05, R07, R08, R10. Mass **158.175 g**. Cost index **167.687**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.82326943 | -0.27326943 | 245.87042 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.82326943 | -0.17326943 | 245.87042 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.94675985 | -0.39675985 | 282.75098 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `2d34d7dec47eb9a0dce01a8d0ec5ea8be18f050a0d15c560e7699d1e2da1bfbe`
- C · `2e5d9afd308067a2d194e5cf066521196ca98831fccfad5f34ae6ae84abc1825`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
