[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 249 · G1

`AMPEL360/LAYOUT-249`

A rejected · B rejected · C rejected

### G1 layout

`1001111100` from R01 to R10. Ribs present · R01, R04, R05, R06, R07, R08. Mass **162.594 g**. Cost index **204.559**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.84304573 | -0.29304573 | 297.07803 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.84304573 | -0.19304573 | 297.07803 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.96950259 | -0.41950259 | 341.63974 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `108fcd23cd242dc066b3ff5022b1a1b05d8bdeefcafc24bffd9912c3e00cb2be`
- C · `e3ec6c3afb7cff6801f928fe793b8e7af24930d9939d1f7d4f0244edcb8bed8c`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
