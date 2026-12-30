[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 250 · G1

`AMPEL360/LAYOUT-250`

A rejected · B rejected · C rejected

### G1 layout

`0101111100` from R01 to R10. Ribs present · R02, R04, R05, R06, R07, R08. Mass **164.480 g**. Cost index **186.285**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.84952351 | -0.29952351 | 297.08611 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.84952351 | -0.19952351 | 297.08611 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.97695204 | -0.42695204 | 341.64903 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `22d515fb08e6edbd620b1490c14122c8d4e0bb856194c781acd67e6eb3b0c735`
- C · `8a285c3601d619cef25a4f58fc2e4dc717189c3988a60a0018f5ae4193904f87`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
