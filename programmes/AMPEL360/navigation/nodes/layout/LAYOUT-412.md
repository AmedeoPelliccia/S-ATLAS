[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 412 · G1

`AMPEL360/LAYOUT-412`

A rejected · B rejected · C rejected

### G1 layout

`0011100110` from R01 to R10. Ribs present · R03, R04, R05, R08, R09. Mass **157.237 g**. Cost index **183.577**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.59032333 | -0.04032333 | 237.57692 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.59032333 | 0.05967667 | 237.57692 | 1 | nominal stress, access |
| C | Rejected | 0.67887182 | -0.12887182 | 273.21346 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `e267d7c2875c177d7f978b3dc0378f6e5b0fb2696d48d0cc1b4c242b5999b343`
- C · `96ad34452e058c572277368c278f78f1939e4ce85d34d5f6665b73cbb53faad9`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
