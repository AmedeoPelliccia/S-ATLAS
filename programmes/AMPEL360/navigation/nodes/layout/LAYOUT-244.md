[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 244 · G1

`AMPEL360/LAYOUT-244`

A rejected · B rejected · C rejected

### G1 layout

`0010111100` from R01 to R10. Ribs present · R03, R05, R06, R07, R08. Mass **157.055 g**. Cost index **189.459**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.99020880 | -0.44020880 | 296.73553 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.99020880 | -0.34020880 | 296.73553 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.13874012 | -0.58874012 | 341.24586 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `075d4d62dccadb58db453dbf1b6350cb062282f3ba8f29f6a48d70232565901a`
- C · `d07140d2713fccc4b22dbd1e6485d676cce7d3ca0103b95942f1232fe744040c`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
