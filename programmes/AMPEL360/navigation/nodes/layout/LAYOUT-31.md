[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 31 · G1

`AMPEL360/LAYOUT-31`

A rejected · B rejected · C rejected

### G1 layout

`1111100000` from R01 to R10. Ribs present · R01, R02, R03, R04, R05. Mass **160.696 g**. Cost index **204.826**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.85454840 | -1.30454840 | 453.56502 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.85454840 | -1.20454840 | 453.56502 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 2.13273066 | -1.58273066 | 521.59977 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `3cc8c140ff13535bcaed1df3f4d34171b6a568c642b1b47d883b3fdc4d069d7c`
- C · `3670ace0fb2f8385f6019e4784e4b00a538d540d93d358405e0d569826c192ca`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
