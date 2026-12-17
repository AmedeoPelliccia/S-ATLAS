[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 253 · G1

`AMPEL360/LAYOUT-253`

A rejected · B rejected · C rejected

### G1 layout

`1011111100` from R01 to R10. Ribs present · R01, R03, R04, R05, R06, R07, R08. Mass **165.881 g**. Cost index **234.196**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.82395006 | -0.27395006 | 296.88292 | 2 | tip deflection, nominal stress, access |
| B | Rejected | 0.82395006 | -0.17395006 | 296.88292 | 2 | tip deflection, nominal stress, access |
| C | Rejected | 0.94754257 | -0.39754257 | 341.41536 | 2 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `35e0c848e2157812d0697cd3c05eb5ec5ab54ea783cd7a72e42afb8ccec79ee8`
- C · `b72300b016bdcce6a81b6eaf254528020fdcd6792b24fe4589e39c37aa6a7381`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
