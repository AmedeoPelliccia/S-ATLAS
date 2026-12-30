[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 670 · G1

`AMPEL360/LAYOUT-670`

A rejected · B rejected · C rejected

### G1 layout

`0111100101` from R01 to R10. Ribs present · R02, R03, R04, R05, R08, R10. Mass **164.219 g**. Cost index **186.116**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.49145158 | 0.05854842 | 89.05555 | 1 | access |
| B | Rejected | 0.49145158 | 0.15854842 | 89.05555 | 1 | access |
| C | Rejected | 0.56516932 | -0.01516932 | 102.41388 | 1 | tip deflection, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `502b7c96b89d549f5fe8c242f9afa28b6aae76c1211fa7b48ba55734ab24abbc`
- C · `b62cea975f1bcaa0568645c7f2bd229189aae5e3624ae89a0806290bf4f464c8`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
