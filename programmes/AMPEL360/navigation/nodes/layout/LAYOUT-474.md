[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 474 · G1

`AMPEL360/LAYOUT-474`

A rejected · B rejected · C rejected

### G1 layout

`0101101110` from R01 to R10. Ribs present · R02, R04, R05, R07, R08, R09. Mass **161.905 g**. Cost index **187.611**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.47113504 | 0.07886496 | 93.54685 | 1 | access |
| B | Rejected | 0.47113504 | 0.17886496 | 93.54685 | 1 | access |
| C | Rejected | 0.54180530 | 0.00819470 | 107.57888 | 1 | access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `a1061df91e1376873702bdc6ad02ddfc730143d04703b41a0c4065d43d0705cc`
- C · `7e482b63e19a94d81b0cd358a4e8263e10cfc37a3d79d42a47e754b6c1f46b19`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
