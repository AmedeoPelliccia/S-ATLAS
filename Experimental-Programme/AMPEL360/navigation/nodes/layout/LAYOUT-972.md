[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 972 · G1

`AMPEL360/LAYOUT-972`

A rejected · B rejected · C rejected

### G1 layout

`0011001111` from R01 to R10. Ribs present · R03, R04, R07, R08, R09, R10. Mass **160.138 g**. Cost index **190.963**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.81452191 | -0.26452191 | 234.81135 | 2 | tip deflection, nominal stress, access |
| B | Rejected | 0.81452191 | -0.16452191 | 234.81135 | 2 | tip deflection, nominal stress, access |
| C | Rejected | 0.93670020 | -0.38670020 | 270.03305 | 2 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `d65e931c7797ec597c48af5dca48ce3aafa3918902b3145ac4cd58c6a7a3b649`
- C · `ff4752471bee3bb393f88d1fc0ebe2f62aeb8e5905d2a5a7fe97623ac32011b1`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
