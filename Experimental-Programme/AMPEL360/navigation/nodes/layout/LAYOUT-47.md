[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 47 · G1

`AMPEL360/LAYOUT-47`

A rejected · B rejected · C rejected

### G1 layout

`1111010000` from R01 to R10. Ribs present · R01, R02, R03, R04, R06. Mass **162.395 g**. Cost index **192.930**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.82862885 | -1.27862885 | 449.89601 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.82862885 | -1.17862885 | 449.89601 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 2.10292318 | -1.55292318 | 517.38041 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `d2b48d1c3c4603443c8111288eb28cd2397dee9cc24f03ec12db46a4d3e33808`
- C · `ead105bceae2f709fded8607d51d28f4b19f45957297ebb6fd6d062feb28bcc2`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
