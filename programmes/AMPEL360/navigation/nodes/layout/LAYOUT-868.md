[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 868 · G1

`AMPEL360/LAYOUT-868`

A rejected · B rejected · C rejected

### G1 layout

`0010011011` from R01 to R10. Ribs present · R03, R06, R07, R09, R10. Mass **155.623 g**. Cost index **177.528**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.60777114 | -0.05777114 | 250.31150 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.60777114 | 0.04222886 | 250.31150 | 0 | nominal stress |
| C | Rejected | 0.69893681 | -0.14893681 | 287.85822 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `e9b4ca3d07c3a92d60d17f3a0765dec8fcde53b097fdf1baeecfdf26315f0bd7`
- C · `c474bf602a1a028cb7968d2159a7fb401ed8d4629d1fa9fefa716bbd5f23ad62`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
