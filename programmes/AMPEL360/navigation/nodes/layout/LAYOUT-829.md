[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 829 · G1

`AMPEL360/LAYOUT-829`

A rejected · B rejected · C rejected

### G1 layout

`1011110011` from R01 to R10. Ribs present · R01, R03, R04, R05, R06, R09, R10. Mass **164.880 g**. Cost index **224.545**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.76157795 | -0.21157795 | 235.07350 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.76157795 | -0.11157795 | 235.07350 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.87581464 | -0.32581464 | 270.33452 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `df2c3ab794c7c23631eea2699feb32dcb6ffa3e0b028336ed564a7d269a55455`
- C · `35d5721f2e16fcbd3ea32e5d8b0a518f3ddec32b88f5218ab6d1db0629a40d11`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
