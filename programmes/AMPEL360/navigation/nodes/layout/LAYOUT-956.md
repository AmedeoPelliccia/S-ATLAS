[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 956 · G1

`AMPEL360/LAYOUT-956`

A rejected · B rejected · C rejected

### G1 layout

`0011110111` from R01 to R10. Ribs present · R03, R04, R05, R06, R08, R09, R10. Mass **165.072 g**. Cost index **207.170**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.53899253 | 0.01100747 | 237.31041 | 1 | nominal stress, access |
| B | Rejected | 0.53899253 | 0.11100747 | 237.31041 | 1 | nominal stress, access |
| C | Rejected | 0.61984141 | -0.06984141 | 272.90697 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `b30eaae49714733557f08780013408025faa55ab03f12175225c82ae7109194c`
- C · `5d754a5433123a9a87d0150dcc854a8fb237462d8a72438d0f456aa880fad119`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
