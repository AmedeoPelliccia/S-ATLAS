[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 637 · G1

`AMPEL360/LAYOUT-637`

A rejected · B rejected · C rejected

### G1 layout

`1011111001` from R01 to R10. Ribs present · R01, R03, R04, R05, R06, R07, R10. Mass **165.326 g**. Cost index **228.835**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.46570075 | 0.08429925 | 91.78011 | 1 | access |
| B | Rejected | 0.46570075 | 0.18429925 | 91.78011 | 1 | access |
| C | Rejected | 0.53555586 | 0.01444414 | 105.54713 | 1 | access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `b3fd0462d753b82ae4582e2102fe25c228137848d981a58b34d769d06133fe3d`
- C · `d3d758aa55e9ccda8bc0c862b6abe2fea256aff23804d8fa2ca17f60d5b42d8f`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
