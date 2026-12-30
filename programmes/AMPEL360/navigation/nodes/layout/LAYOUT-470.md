[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 470 · G1

`AMPEL360/LAYOUT-470`

A rejected · B rejected · C rejected

### G1 layout

`0110101110` from R01 to R10. Ribs present · R02, R03, R05, R07, R08, R09. Mass **160.060 g**. Cost index **201.412**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.47846961 | 0.07153039 | 93.60946 | 1 | access |
| B | Rejected | 0.47846961 | 0.17153039 | 93.60946 | 1 | access |
| C | Rejected | 0.55024005 | -0.00024005 | 107.65088 | 1 | tip deflection, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `6cfdb5a0b28b97e731fd099621dec8bae51731467acfa1596b928ab3d24f2bc4`
- C · `12ca0ae2c3cc46d1af43ae9d9f760bfa89d91d463bfdadbb4a27e9408457349b`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
