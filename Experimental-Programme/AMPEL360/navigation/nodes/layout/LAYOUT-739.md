[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 739 · G1

`AMPEL360/LAYOUT-739`

A rejected · B rejected · C rejected

### G1 layout

`1100011101` from R01 to R10. Ribs present · R01, R02, R06, R07, R08, R10. Mass **163.568 g**. Cost index **186.192**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.76808279 | -0.21808279 | 233.05947 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.76808279 | -0.11808279 | 233.05947 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.88329521 | -0.33329521 | 268.01839 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `89d8b3156900299e68989be2f310bafd10b5186b0e0c10ec2080cea17e4abee5`
- C · `f0158e30bb50c78477a240473a3ee2d29034654a870eec83be5bfefbea21ff02`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
