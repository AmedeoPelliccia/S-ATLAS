[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 524 · G1

`AMPEL360/LAYOUT-524`

A rejected · B rejected · C rejected

### G1 layout

`0011000001` from R01 to R10. Ribs present · R03, R04, R10. Mass **151.947 g**. Cost index **141.638**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.78005073 | -1.23005073 | 385.49140 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.78005073 | -1.13005073 | 385.49140 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 2.04705834 | -1.49705834 | 443.31511 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `ef3d61c4c724dd842016665f0a2b36537f5dcfd8ce69ac940fa9965f1e47aa57`
- C · `4880caf47401a29e4d7da20ae06e3aab069bac6804020beccb4cc9d27820fe95`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
