[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 32 · G1

`AMPEL360/LAYOUT-32`

A rejected · B rejected · C rejected

### G1 layout

`0000010000` from R01 to R10. Ribs present · R06. Mass **144.700 g**. Cost index **107.928**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 2.55800849 | -2.00800849 | 442.17125 | 0 | tip deflection, nominal stress |
| B | Rejected | 2.55800849 | -1.90800849 | 442.17125 | 0 | tip deflection, nominal stress |
| C | Rejected | 2.94170976 | -2.39170976 | 508.49694 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `6170c3358304b77adf545c2ae46aa75ac5e30bb22f101583e184b35ab83deb86`
- C · `d552dd8b12d1e10e936407e14800d1c7164f5151c89bb45f0afb16b6b57f903c`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
