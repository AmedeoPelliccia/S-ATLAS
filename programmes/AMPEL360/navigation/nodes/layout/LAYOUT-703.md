[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 703 · G1

`AMPEL360/LAYOUT-703`

A rejected · B rejected · C rejected

### G1 layout

`1111110101` from R01 to R10. Ribs present · R01, R02, R03, R04, R05, R06, R08, R10. Mass **172.418 g**. Cost index **233.445**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.45287207 | 0.09712793 | 81.10642 | 1 | access |
| B | Rejected | 0.45287207 | 0.19712793 | 81.10642 | 1 | access |
| C | Rejected | 0.52080288 | 0.02919712 | 93.27239 | 1 | access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `9670e1749933cfc5e55ad723502069e7817092139c9fb78500357dcfcef30b31`
- C · `cfc23b475da7ba77762741edbc9339f7fb151cfe3e0ceccc6ae59c0597f7fa5a`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
