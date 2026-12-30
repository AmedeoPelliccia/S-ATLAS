[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 706 · G1

`AMPEL360/LAYOUT-706`

A rejected · B rejected · C rejected

### G1 layout

`0100001101` from R01 to R10. Ribs present · R02, R07, R08, R10. Mass **155.369 g**. Cost index **145.363**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.58848766 | -1.03848766 | 349.02518 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.58848766 | -0.93848766 | 349.02518 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.82676081 | -1.27676081 | 401.37895 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `3be7dde3e5b37e06092c437519e3e9a4bb8d7c0efc279bf724136bd50eede92a`
- C · `6b7b64ff398f12aafd3aded4d32764c98516eb0ff0dd1d54e21a4c567f3e9e04`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
