[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 846 · G1

`AMPEL360/LAYOUT-846`

A rejected · B rejected · C rejected

### G1 layout

`0111001011` from R01 to R10. Ribs present · R02, R03, R04, R07, R09, R10. Mass **161.832 g**. Cost index **191.064**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.80254053 | -0.25254053 | 240.01621 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.80254053 | -0.15254053 | 240.01621 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.92292161 | -0.37292161 | 276.01864 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `ac1c040f87707c3ff9ab0e2d3f36d77828e70c3ae33ce903c6266ec163d2d0bc`
- C · `22e541c4f800f76e698126eb5d3e95a6c78351fe82ba7842d38445ebbd4a9fc1`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
