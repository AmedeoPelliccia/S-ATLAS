[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 448 · G1

`AMPEL360/LAYOUT-448`

A rejected · B rejected · C rejected

### G1 layout

`0000001110` from R01 to R10. Ribs present · R07, R08, R09. Mass **148.386 g**. Cost index **142.824**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 2.17431292 | -1.62431292 | 404.81033 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 2.17431292 | -1.52431292 | 404.81033 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 2.50045985 | -1.95045985 | 465.53188 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `324abe88751497117de92dc7b38e99e97ce54797c34d006446493bd6c89738f8`
- C · `e77e6048217fdc321d93fee7661665c1157592f65cae02d3184ded3c91864beb`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
