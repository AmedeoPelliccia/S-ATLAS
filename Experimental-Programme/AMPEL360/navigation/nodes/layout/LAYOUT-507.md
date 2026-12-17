[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 507 · G1

`AMPEL360/LAYOUT-507`

A rejected · B rejected · C rejected

### G1 layout

`1101111110` from R01 to R10. Ribs present · R01, R02, R04, R05, R06, R07, R08, R09. Mass **170.104 g**. Cost index **234.941**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.42745379 | 0.12254621 | 94.87273 | 1 | access |
| B | Rejected | 0.42745379 | 0.22254621 | 94.87273 | 1 | access |
| C | Rejected | 0.49157185 | 0.05842815 | 109.10364 | 1 | access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `c3c02ff9b01e11d33b0676e00444515be5972a22bef1228b86cff3a22771ffa8`
- C · `558bd745875266fa24c971ddeec4c420338b7d38dca813c5ff8bbd06ac51d8ca`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
