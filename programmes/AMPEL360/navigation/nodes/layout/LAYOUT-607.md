[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 607 · G1

`AMPEL360/LAYOUT-607`

A rejected · B rejected · C rejected

### G1 layout

`1111101001` from R01 to R10. Ribs present · R01, R02, R03, R04, R05, R07, R10. Mass **166.403 g**. Cost index **229.035**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.48949134 | 0.06050866 | 93.16176 | 1 | access |
| B | Rejected | 0.48949134 | 0.16050866 | 93.16176 | 1 | access |
| C | Rejected | 0.56291504 | -0.01291504 | 107.13602 | 1 | tip deflection, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `869d460331287abe96617ad510972595a5bee1aa6548c7ba2d3b317f9b02bdd0`
- C · `e8ff95c58edebe4015d8d10072995f3ca1e99ab959e5653b5a57a858c944db67`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
