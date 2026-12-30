[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 993 · G1

`AMPEL360/LAYOUT-993`

A rejected · B rejected · C rejected

### G1 layout

`1000011111` from R01 to R10. Ribs present · R01, R06, R07, R08, R09, R10. Mass **159.916 g**. Cost index **191.319**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.78012974 | -0.23012974 | 243.75340 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.78012974 | -0.13012974 | 243.75340 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.89714920 | -0.34714920 | 280.31641 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `fff59ca9631a03e7999c77b34968e0ab652d7e5877536d9dbc195c9b94adec78`
- C · `39704e1dee26478314345b779be1b2dc04f77c97d6c0df74ebd406b1174af39c`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
