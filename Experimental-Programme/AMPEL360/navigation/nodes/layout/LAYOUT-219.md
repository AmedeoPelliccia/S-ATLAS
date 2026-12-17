[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 219 · G1

`AMPEL360/LAYOUT-219`

A rejected · B rejected · C rejected

### G1 layout

`1101101100` from R01 to R10. Ribs present · R01, R02, R04, R05, R07, R08. Mass **163.670 g**. Cost index **204.759**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.85116492 | -0.30116492 | 296.60269 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.85116492 | -0.20116492 | 296.60269 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.97883966 | -0.42883966 | 341.09309 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `af171282da8f138d0be3d6743c211826056cc82d962f8b165cb45e044f69e048`
- C · `020499a49290864f39e4bfcbcaba3f3212673852db1689432dfb3eb6702c48b5`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
