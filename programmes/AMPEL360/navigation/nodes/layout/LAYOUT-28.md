[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 28 · G1

`AMPEL360/LAYOUT-28`

A rejected · B rejected · C rejected

### G1 layout

`0011100000` from R01 to R10. Ribs present · R03, R04, R05. Mass **151.421 g**. Cost index **158.797**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.99704218 | -1.44704218 | 454.45284 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.99704218 | -1.34704218 | 454.45284 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 2.29659851 | -1.74659851 | 522.62077 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `2cdb451284d4bd42ae124b14211df2365b465a0af0a1b7a45d9cc501ee6232a4`
- C · `9eabf888462e577f7069ea605d99212059b9b09414392f2201bc856c9bc46dd7`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
