[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 200 · G1

`AMPEL360/LAYOUT-200`

A rejected · B rejected · C rejected

### G1 layout

`0001001100` from R01 to R10. Ribs present · R04, R07, R08. Mass **151.590 g**. Cost index **136.406**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.26058375 | -0.71058375 | 287.32046 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.26058375 | -0.61058375 | 287.32046 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.44967131 | -0.89967131 | 330.41853 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `0a0d6fa242c8bf3e8e5813da3c219365031f731844f6d5c195c91e7903c97281`
- C · `9deb82d385506491e3074cc4539191e8f71be5e9469fd2a65851277a17142e96`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
