[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 110 · G1

`AMPEL360/LAYOUT-110`

A rejected · B rejected · C rejected

### G1 layout

`0111011000` from R01 to R10. Ribs present · R02, R03, R04, R06, R07. Mass **161.076 g**. Cost index **179.073**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.92544863 | -0.37544863 | 310.26613 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.92544863 | -0.27544863 | 310.26613 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.06426593 | -0.51426593 | 356.80605 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `96f8a1bcfb70bf831c48f355475ef61aafebc54ffe3506646cd33e0050e8284c`
- C · `f98bf35d8fd0df72bc9fa7efaf57db43f74d401d6fc40122c927ac2069ccd826`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
