[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 351 · G1

`AMPEL360/LAYOUT-351`

A rejected · B rejected · C rejected

### G1 layout

`1111101010` from R01 to R10. Ribs present · R01, R02, R03, R04, R05, R07, R09. Mass **165.001 g**. Cost index **234.624**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.49666980 | 0.05333020 | 102.85168 | 1 | access |
| B | Rejected | 0.49666980 | 0.15333020 | 102.85168 | 1 | access |
| C | Rejected | 0.57117027 | -0.02117027 | 118.27943 | 1 | tip deflection, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `2ae8c637c88d9763ce95760d787ed9142cee465268046953c035fedfeaea5a4a`
- C · `2668e4c52ce82c4c1ddda41d4eb7758b8297c50f2ebdce5d239f34548e3fe0a1`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
