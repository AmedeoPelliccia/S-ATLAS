[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 715 · G1

`AMPEL360/LAYOUT-715`

A rejected · B rejected · C rejected

### G1 layout

`1101001101` from R01 to R10. Ribs present · R01, R02, R04, R07, R08, R10. Mass **164.196 g**. Cost index **187.601**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.79252359 | -0.24252359 | 238.22125 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.79252359 | -0.14252359 | 238.22125 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.91140213 | -0.36140213 | 273.95444 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `73ee195f160cf64a04a1fb0baad28a29ad64d3a9b81b730cfdb5bf5bbfbea929`
- C · `08cc6aa8c95caaf3bff992bcc7e81ebbc913e2b6b9cae55af11b37e3a1bf2df4`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
