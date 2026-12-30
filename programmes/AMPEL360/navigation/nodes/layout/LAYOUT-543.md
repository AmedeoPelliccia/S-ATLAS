[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 543 · G1

`AMPEL360/LAYOUT-543`

A rejected · B rejected · C rejected

### G1 layout

`1111100001` from R01 to R10. Ribs present · R01, R02, R03, R04, R05, R10. Mass **164.027 g**. Cost index **209.991**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.88968510 | -0.33968510 | 248.50062 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.88968510 | -0.23968510 | 248.50062 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.02313787 | -0.47313787 | 285.77571 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `e69e7e62ec08f9bf414ec438d5b4a6b5ab301f8f9fc8481bbcd6544189bca90c`
- C · `4501a8bb761e70c7290d4ebe39c027abcb72a5c3281da678e85258df33851811`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
