[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 408 · G1

`AMPEL360/LAYOUT-408`

A rejected · B rejected · C rejected

### G1 layout

`0001100110` from R01 to R10. Ribs present · R04, R05, R08, R09. Mass **153.949 g**. Cost index **156.440**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.62126083 | -0.07126083 | 247.48080 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.62126083 | 0.02873917 | 247.48080 | 0 | nominal stress |
| C | Rejected | 0.71444996 | -0.16444996 | 284.60291 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `31652802718ffaa50173f98d45fc4e5f64c94e5e09547b281fbe41dfc62bed61`
- C · `2d2d36504aaefb21dd52a7cd21053fc8c7ada27896e0a862337c343419a0f648`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
