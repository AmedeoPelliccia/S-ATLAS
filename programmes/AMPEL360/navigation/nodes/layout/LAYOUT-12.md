[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 12 · G1

`AMPEL360/LAYOUT-12`

A rejected · B rejected · C rejected

### G1 layout

`0011000000` from R01 to R10. Ribs present · R03, R04. Mass **148.616 g**. Cost index **136.473**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 2.94997170 | -2.39997170 | 531.69430 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 2.94997170 | -2.29997170 | 531.69430 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 3.39246745 | -2.84246745 | 611.44845 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `0ac348966a3a73b74a8db2d61ac3214aa6b0bf25d4848b1983d087a2f6155f13`
- C · `2f2b369ce1fa99e8d5c005beb745162a57a767de4cec24c91c9088232ee53a60`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
