[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 485 · G1

`AMPEL360/LAYOUT-485`

A rejected · B rejected · C rejected

### G1 layout

`1010011110` from R01 to R10. Ribs present · R01, R03, R06, R07, R08, R09. Mass **159.873 g**. Cost index **205.290**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.47601176 | 0.07398824 | 97.10102 | 1 | access |
| B | Rejected | 0.47601176 | 0.17398824 | 97.10102 | 1 | access |
| C | Rejected | 0.54741352 | 0.00258648 | 111.66617 | 1 | access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `ab59ac6471614dcb23ab065106279853c5c7dd23201cfa092315dcf48b661d12`
- C · `35ad94cfac1ef1eadb5e9652db7cdc1e82cc4a6fb6cc0aa5673974756417ca55`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
