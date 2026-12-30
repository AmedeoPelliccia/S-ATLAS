[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 270 · G1

`AMPEL360/LAYOUT-270`

A rejected · B rejected · C rejected

### G1 layout

`0111000010` from R01 to R10. Ribs present · R02, R03, R04, R09. Mass **156.126 g**. Cost index **162.855**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.69988595 | -1.14988595 | 393.91377 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.69988595 | -1.04988595 | 393.91377 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.95486884 | -1.40486884 | 453.00084 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `032abe3098f89a0ed2dd997b31155fff718edc46dbcae13a150d8025e45c177b`
- C · `c7e6f6cabbde2a1cadbe429d1f105e172cd7dd6da875fe625aeda0d7cc04b234`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
