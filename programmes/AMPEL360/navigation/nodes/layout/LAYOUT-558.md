[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 558 · G1

`AMPEL360/LAYOUT-558`

A rejected · B rejected · C rejected

### G1 layout

`0111010001` from R01 to R10. Ribs present · R02, R03, R04, R06, R10. Mass **162.032 g**. Cost index **165.194**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.88511721 | -0.33511721 | 237.09626 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.88511721 | -0.23511721 | 237.09626 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.01788479 | -0.46788479 | 272.66069 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `6155c25b4bd9a54b90a74700da2f5a87b3222d2889623bcc8435713d84483612`
- C · `c1e46a084d5bc4842ca1c5c2ab850d4435856787aed2e4c0fd99b82eb32e9638`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
