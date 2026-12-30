[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 222 · G1

`AMPEL360/LAYOUT-222`

A rejected · B rejected · C rejected

### G1 layout

`0111101100` from R01 to R10. Ribs present · R02, R03, R04, R05, R07, R08. Mass **163.264 g**. Cost index **201.494**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.84562558 | -0.29562558 | 296.33020 | 2 | tip deflection, nominal stress, access |
| B | Rejected | 0.84562558 | -0.19562558 | 296.33020 | 2 | tip deflection, nominal stress, access |
| C | Rejected | 0.97246942 | -0.42246942 | 340.77973 | 2 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `9d2a527d53d6a182149532a8087aa70a16a354703c9fbca01e20d5b8ae6907c0`
- C · `b2ae2bdf383b20a4047fdba8fd46a6ae8a6f26edf25bdb98b25f0ba96716ccc5`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
