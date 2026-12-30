[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 503 · G1

`AMPEL360/LAYOUT-503`

A rejected · B rejected · C rejected

### G1 layout

`1110111110` from R01 to R10. Ribs present · R01, R02, R03, R05, R06, R07, R08, R09. Mass **168.259 g**. Cost index **248.742**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.43119966 | 0.11880034 | 95.16447 | 1 | access |
| B | Rejected | 0.43119966 | 0.21880034 | 95.16447 | 1 | access |
| C | Rejected | 0.49587961 | 0.05412039 | 109.43914 | 1 | access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `82b8ffdea21c9db429d1075a8f9f2ad543cab752825ec8339a9fafd95d209932`
- C · `28a99b46eb7c261b7aa5abbc895ea40377f3d03943dcf481761c7f178dfdca96`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
