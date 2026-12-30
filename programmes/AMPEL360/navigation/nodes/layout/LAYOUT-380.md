[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 380 · G1

`AMPEL360/LAYOUT-380`

A rejected · B rejected · C rejected

### G1 layout

`0011111010` from R01 to R10. Ribs present · R03, R04, R05, R06, R07, R09. Mass **160.230 g**. Cost index **205.523**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.59229165 | -0.04229165 | 236.91297 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.59229165 | 0.05770835 | 236.91297 | 1 | nominal stress, access |
| C | Rejected | 0.68113540 | -0.13113540 | 272.44991 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `37158a0ff2aa0b81a22c7dcff661086cb55e205d79336d66116c8f1a00663fc6`
- C · `15ef993fe230ad26d1a0dd88b98df1b081678c4f40ba05774858f487011da982`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
