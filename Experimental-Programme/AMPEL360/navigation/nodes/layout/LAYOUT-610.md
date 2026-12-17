[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 610 · G1

`AMPEL360/LAYOUT-610`

A rejected · B rejected · C rejected

### G1 layout

`0100011001` from R01 to R10. Ribs present · R02, R06, R07, R10. Mass **155.987 g**. Cost index **145.265**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.83205695 | -0.28205695 | 234.59672 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.83205695 | -0.18205695 | 234.59672 | 0 | tip deflection, nominal stress |
| C | Rejected | 0.95686549 | -0.40686549 | 269.78623 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `14d58419ca728cc6725a09d311ffcd0c83f035ce15c64004f73f43b3352fb8c2`
- C · `112d4846d856d76d9cd533bcd1c34c6b2f47d2a8bd5ae8711b5ed496b19f9fd1`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
