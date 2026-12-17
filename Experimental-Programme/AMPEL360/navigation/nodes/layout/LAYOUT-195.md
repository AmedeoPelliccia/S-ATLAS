[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 195 · G1

`AMPEL360/LAYOUT-195`

A rejected · B rejected · C rejected

### G1 layout

`1100001100` from R01 to R10. Ribs present · R01, R02, R07, R08. Mass **155.732 g**. Cost index **168.099**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.86567232 | -1.31567232 | 335.68939 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.86567232 | -1.21567232 | 335.68939 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 2.14552316 | -1.59552316 | 386.04280 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `8da14a69259687dc813ac5dfa636b05a17c2cb954dd9bf508b7b865cf778405d`
- C · `047dd94fafcd8d3fd5d1e9c6426114f667648bd17e1687f29a7937b42ef1a18d`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
