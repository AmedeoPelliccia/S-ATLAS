[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 20 · G1

`AMPEL360/LAYOUT-20`

A rejected · B rejected · C rejected

### G1 layout

`0010100000` from R01 to R10. Ribs present · R03, R05. Mass **146.288 g**. Cost index **142.960**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 2.05209510 | -1.50209510 | 454.00819 | 0 | tip deflection, nominal stress |
| B | Rejected | 2.05209510 | -1.40209510 | 454.00819 | 0 | tip deflection, nominal stress |
| C | Rejected | 2.35990936 | -1.80990936 | 522.10942 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `40a1ff2ffdc176a4ce7606d1dadf01073dfd11c2ce6a1cd0c9ee5d4e7e5d4675`
- C · `4d10249fbb500efbc573c5cc4ff6cf567b4c34c07785a1cc6682d05545be33ac`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
