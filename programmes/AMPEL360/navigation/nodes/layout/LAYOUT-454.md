[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 454 · G1

`AMPEL360/LAYOUT-454`

A rejected · B rejected · C rejected

### G1 layout

`0110001110` from R01 to R10. Ribs present · R02, R03, R07, R08, R09. Mass **157.255 g**. Cost index **179.089**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.80409474 | -0.25409474 | 248.09411 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.80409474 | -0.15409474 | 248.09411 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.92470896 | -0.37470896 | 285.30823 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `a59ec138aea5e150217cb5eea6586bed80b1eac17c78c3f4ed9cc30f065b7b1f`
- C · `4ec548998e372d278712333ef732124b09769a5a1099d67587185bbe7a3498af`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
