[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 700 · G1

`AMPEL360/LAYOUT-700`

A rejected · B rejected · C rejected

### G1 layout

`0011110101` from R01 to R10. Ribs present · R03, R04, R05, R06, R08, R10. Mass **163.143 g**. Cost index **187.416**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.58941317 | -0.03941317 | 237.29361 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.58941317 | 0.06058683 | 237.29361 | 1 | nominal stress, access |
| C | Rejected | 0.67782515 | -0.12782515 | 272.88765 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `9985106acb61099eb337a58afc416a80a77ad6ada99354f982ba0908c0002941`
- C · `6e5a853259ca390886c4a26f53dfee0732472b57693525e47d84d3823d41884a`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
