[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 961 · G1

`AMPEL360/LAYOUT-961`

A rejected · B rejected · C rejected

### G1 layout

`1000001111` from R01 to R10. Ribs present · R01, R07, R08, R09, R10. Mass **155.412 g**. Cost index **180.891**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.57644569 | -1.02644569 | 352.56358 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.57644569 | -0.92644569 | 352.56358 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.81291254 | -1.26291254 | 405.44812 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `d6d72101cbf8f0c545c6d2efc380b69dccc1d9a1b27097dd736b4f8b7f0adeda`
- C · `98bbbf97e7bcd66113e5116ad99b0c5589b78cb0f2a83945498b8ee3aa64ece7`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
