[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 234 · G1

`AMPEL360/LAYOUT-234`

A rejected · B rejected · C rejected

### G1 layout

`0101011100` from R01 to R10. Ribs present · R02, R04, R06, R07, R08. Mass **161.675 g**. Cost index **157.462**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.87737860 | -0.32737860 | 296.02475 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.87737860 | -0.22737860 | 296.02475 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.00898539 | -0.45898539 | 340.42847 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `439a83b42db126fcab320d10779214e2e58189a8c5779bb4261f8b8e279008eb`
- C · `fd8c5f40a0e22fef05ea9c6b8fc8226fc88b679b8071f6c7c99b73150aabd03f`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
