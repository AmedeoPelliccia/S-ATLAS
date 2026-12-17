[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 711 · G1

`AMPEL360/LAYOUT-711`

A rejected · B rejected · C rejected

### G1 layout

`1110001101` from R01 to R10. Ribs present · R01, R02, R03, R07, R08, R10. Mass **162.351 g**. Cost index **201.401**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.80703425 | -0.25703425 | 245.58865 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.80703425 | -0.15703425 | 245.58865 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.92808938 | -0.37808938 | 282.42695 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `8c1641370a20e2b272587902dbd19c4dfffb26a022fc51868e166cc5d0e303d6`
- C · `b74d55c25e009b1c11578b5efa068cc0dd10ba3aae5cf61d97931b7a7388a6f9`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
