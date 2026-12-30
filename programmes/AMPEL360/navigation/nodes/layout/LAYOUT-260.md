[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 260 · G1

`AMPEL360/LAYOUT-260`

A rejected · B rejected · C rejected

### G1 layout

`0010000010` from R01 to R10. Ribs present · R03, R09. Mass **145.412 g**. Cost index **136.391**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.88814772 | -1.33814772 | 397.59817 | 0 | tip deflection, nominal stress |
| B | Rejected | 1.88814772 | -1.23814772 | 397.59817 | 0 | tip deflection, nominal stress |
| C | Rejected | 2.17136988 | -1.62136988 | 457.23790 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `763ee4129b4bc57203ddcad2cfea64b36f8580e5de01d020533809cfa744446f`
- C · `b4ab807f32d98cec566656f1d9f472421ddba4b495834e9d58cf76f926894c48`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
