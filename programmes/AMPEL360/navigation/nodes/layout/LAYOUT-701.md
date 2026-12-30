[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 701 · G1

`AMPEL360/LAYOUT-701`

A rejected · B rejected · C rejected

### G1 layout

`1011110101` from R01 to R10. Ribs present · R01, R03, R04, R05, R06, R08, R10. Mass **166.837 g**. Cost index **216.317**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.46914093 | 0.08085907 | 91.31719 | 1 | access |
| B | Rejected | 0.46914093 | 0.18085907 | 91.31719 | 1 | access |
| C | Rejected | 0.53951207 | 0.01048793 | 105.01477 | 1 | access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `1ae8d44b396c533d8cbfd680ca6dbb3b4966f08bc225e3c42b50b3f2ae8861d0`
- C · `80816efcf0070d1a023994d7ada1b4312da191126102374a9d13e7e5a5797c8e`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
