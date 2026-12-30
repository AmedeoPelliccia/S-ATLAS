[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 742 · G1

`AMPEL360/LAYOUT-742`

A rejected · B rejected · C rejected

### G1 layout

`0110011101` from R01 to R10. Ribs present · R02, R03, R06, R07, R08, R10. Mass **163.161 g**. Cost index **183.928**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.46898544 | 0.08101456 | 87.23906 | 1 | access |
| B | Rejected | 0.46898544 | 0.18101456 | 87.23906 | 1 | access |
| C | Rejected | 0.53933326 | 0.01066674 | 100.32492 | 1 | access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `705f939fc1a92f6066a7b3019761805ea2f9639ba84815c4b336d033335f7c9f`
- C · `caa234dceaca0a91e1ac6d7b2be0bc76707d18092ffcd082ac20eff0381df376`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
