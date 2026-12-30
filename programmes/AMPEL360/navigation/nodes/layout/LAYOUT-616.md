[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 616 · G1

`AMPEL360/LAYOUT-616`

A rejected · B rejected · C rejected

### G1 layout

`0001011001` from R01 to R10. Ribs present · R04, R06, R07, R10. Mass **155.539 g**. Cost index **143.973**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.64785466 | -0.09785466 | 246.67794 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.64785466 | 0.00214534 | 246.67794 | 0 | nominal stress |
| C | Rejected | 0.74503286 | -0.19503286 | 283.67963 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `e97445e093c1306ee0c14ac61f1387e3ccbc042d03e86f209c6fd79fdfd0bcbc`
- C · `1d3706e415828b1957a065564434c12a39da7e4efb3397d2bcabed0c06d5a990`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
