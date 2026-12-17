[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 203 · G1

`AMPEL360/LAYOUT-203`

A rejected · B rejected · C rejected

### G1 layout

`1101001100` from R01 to R10. Ribs present · R01, R02, R04, R07, R08. Mass **160.865 g**. Cost index **179.935**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.13835802 | -0.58835802 | 287.05576 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.13835802 | -0.48835802 | 287.05576 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.30911172 | -0.75911172 | 330.11412 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `f16fcbd1492e7b3e9d01ca2dfa8d25e411fec885980f3ed8e3f8da191f033d02`
- C · `1e414bda3e7e1325f1d8a6734a66e46dcba9695d9fdacee843a299d5fbdb8b3b`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
