[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 457 · G1

`AMPEL360/LAYOUT-457`

A rejected · B rejected · C rejected

### G1 layout

`1001001110` from R01 to R10. Ribs present · R01, R04, R07, R08, R09. Mass **157.213 g**. Cost index **181.062**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.79210238 | -0.24210238 | 236.12889 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.79210238 | -0.14210238 | 236.12889 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.91091773 | -0.36091773 | 271.54823 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `d2b11bd0709f9112270ed6764fee82c85c44d21824d2718fac844fa14cc58207`
- C · `6767fc8df7aea15e64fa1cf5de1f0050dadf17056b5dfa0968e80655fb530934`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
