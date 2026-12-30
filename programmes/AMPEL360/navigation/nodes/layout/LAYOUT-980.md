[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 980 · G1

`AMPEL360/LAYOUT-980`

A rejected · B rejected · C rejected

### G1 layout

`0010101111` from R01 to R10. Ribs present · R03, R05, R07, R08, R09, R10. Mass **157.810 g**. Cost index **199.950**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.59319712 | -0.04319712 | 249.22528 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.59319712 | 0.05680288 | 249.22528 | 1 | nominal stress, access |
| C | Rejected | 0.68217669 | -0.13217669 | 286.60907 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `d53b9b1fd183c7d0ba009e5c672a7b04507475b30f8d86beeb70545a1e5616d9`
- C · `80114a8042df6e3adca956ef179454114642d400a2f6ccf8d6e750a831f655df`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
