[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 232 · G1

`AMPEL360/LAYOUT-232`

A rejected · B rejected · C rejected

### G1 layout

`0001011100` from R01 to R10. Ribs present · R04, R06, R07, R08. Mass **156.094 g**. Cost index **146.834**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.00731339 | -0.45731339 | 295.87645 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.00731339 | -0.35731339 | 295.87645 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.15841039 | -0.60841039 | 340.25792 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `6dc17acad064c34bef78ea12c70ecef69d34aeac90dc79563d5efde4d708ffd7`
- C · `bb9a93b3806af0d6a4e1840d9f8befd728f324bd1e8304bcc73d9dba8f81ee0a`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
