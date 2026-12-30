[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 76 · G1

`AMPEL360/LAYOUT-76`

A rejected · B rejected · C rejected

### G1 layout

`0011001000` from R01 to R10. Ribs present · R03, R04, R07. Mass **150.991 g**. Cost index **153.017**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.33724342 | -0.78724342 | 303.01246 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.33724342 | -0.68724342 | 303.01246 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.53782994 | -0.98782994 | 348.46433 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `9c70eade928b0503975bb7b8919a01f24fd47da65385e0e7ecd9d1b0f6fb0281`
- C · `5bc771e4dc7cb045517ee87d6fe58a2659b9c68e92b8350159d454dd91aaa068`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
