[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 224 · G1

`AMPEL360/LAYOUT-224`

A rejected · B rejected · C rejected

### G1 layout

`0000011100` from R01 to R10. Ribs present · R06, R07, R08. Mass **150.962 g**. Cost index **137.498**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.65255718 | -1.10255718 | 322.89542 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.65255718 | -1.00255718 | 322.89542 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.90044076 | -1.35044076 | 371.32973 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `2a72aa7e4275f32813a1029f85169947edc43acc3de61e249a16fdfbaa7e68c8`
- C · `c2129fe56e0dd5ef2bb1de3736c05b90b536f9d1c4a988743f51c7429a78b13d`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
