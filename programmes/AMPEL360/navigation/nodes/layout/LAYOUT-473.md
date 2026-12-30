[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 473 · G1

`AMPEL360/LAYOUT-473`

A rejected · B rejected · C rejected

### G1 layout

`1001101110` from R01 to R10. Ribs present · R01, R04, R05, R07, R08, R09. Mass **160.019 g**. Cost index **205.885**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.46496763 | 0.08503237 | 93.50268 | 1 | access |
| B | Rejected | 0.46496763 | 0.18503237 | 93.50268 | 1 | access |
| C | Rejected | 0.53471277 | 0.01528723 | 107.52808 | 1 | access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `e16d9e2c3cd402c93260723b63f265ee58bd466b437833c04b1a8168fe1c50be`
- C · `cf3f83edb0dd99f29dfcac3132a58bcddeb2065a11206fdec3df3aab86c891ba`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
