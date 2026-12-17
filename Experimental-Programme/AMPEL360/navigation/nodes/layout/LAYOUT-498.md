[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 498 · G1

`AMPEL360/LAYOUT-498`

A rejected · B rejected · C rejected

### G1 layout

`0100111110` from R01 to R10. Ribs present · R02, R05, R06, R07, R08, R09. Mass **161.277 g**. Cost index **190.203**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.74871817 | -0.19871817 | 234.72961 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.74871817 | -0.09871817 | 234.72961 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.86102590 | -0.31102590 | 269.93905 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `542cc7f2370f65cb6fe049ba130d458c1813eebe870b3bfeec66a12c21e99d97`
- C · `b9a7c9253a67b1a2eb755218eea759db599c186d83e71e6a9bfc6ccec89b039e`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
