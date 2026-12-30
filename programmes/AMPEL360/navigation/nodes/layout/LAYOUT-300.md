[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 300 · G1

`AMPEL360/LAYOUT-300`

A rejected · B rejected · C rejected

### G1 layout

`0011010010` from R01 to R10. Ribs present · R03, R04, R06, R09. Mass **155.049 g**. Cost index **160.155**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.01056337 | -0.46056337 | 243.99080 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.01056337 | -0.36056337 | 243.99080 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.16214787 | -0.61214787 | 280.58942 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `ebfb23bf9c64f663cd869a8c476d4c5a5efa5a0c575ffcd43230abd9350feb37`
- C · `f543feba740a0590ae9602e19f9d3f4cd9b262389e9846bc3aa746831b6f136b`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
