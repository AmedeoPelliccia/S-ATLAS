[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 604 · G1

`AMPEL360/LAYOUT-604`

A rejected · B rejected · C rejected

### G1 layout

`0011101001` from R01 to R10. Ribs present · R03, R04, R05, R07, R10. Mass **157.127 g**. Cost index **183.006**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.62259885 | -0.07259885 | 237.21508 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.62259885 | 0.02740115 | 237.21508 | 1 | nominal stress, access |
| C | Rejected | 0.71598867 | -0.16598867 | 272.79734 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `a365184328ef8f021991da700b93523319af15f60d1613ffc605958ebcbfc54f`
- C · `21931badff071b84642771eb7ff28cd454bd7a04b77575013543833d3c5f23d4`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
