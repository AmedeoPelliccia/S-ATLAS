[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 180 · G1

`AMPEL360/LAYOUT-180`

A rejected · B rejected · C rejected

### G1 layout

`0010110100` from R01 to R10. Ribs present · R03, R05, R06, R08. Mass **154.679 g**. Cost index **166.415**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.05469501 | -0.50469501 | 306.61550 | 0 | tip deflection, nominal stress |
| B | Rejected | 1.05469501 | -0.40469501 | 306.61550 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.21289926 | -0.66289926 | 352.60782 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `19bc8821d5f29c483ce67695189681b35f41f99192f801f4d5a5c3ef70689021`
- C · `4887c034c0ce2c575ed7a0bd636a29db42cc2bd7a6f05d9382d8a1649ca1083b`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
