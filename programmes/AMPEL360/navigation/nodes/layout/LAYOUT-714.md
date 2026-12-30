[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 714 · G1

`AMPEL360/LAYOUT-714`

A rejected · B rejected · C rejected

### G1 layout

`0101001101` from R01 to R10. Ribs present · R02, R04, R07, R08, R10. Mass **160.502 g**. Cost index **154.699**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.81052982 | -0.26052982 | 237.67323 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.81052982 | -0.16052982 | 237.67323 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.93210929 | -0.38210929 | 273.32421 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `19f152f1568a7bc0bfcbbafac4ebdfd40e5471b617adef4032474d6a0d8eb3ae`
- C · `2b46a4af6fbb0c37cbe2ba9fecfabc1d373cdddf078d5e6b5cf3153972f9264a`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
