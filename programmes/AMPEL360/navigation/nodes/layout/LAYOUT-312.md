[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 312 · G1

`AMPEL360/LAYOUT-312`

A rejected · B rejected · C rejected

### G1 layout

`0001110010` from R01 to R10. Ribs present · R04, R05, R06, R09. Mass **154.567 g**. Cost index **156.842**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.99388210 | -0.44388210 | 248.46527 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.99388210 | -0.34388210 | 248.46527 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.14296441 | -0.59296441 | 285.73506 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `0b7cf686c9fd1d235d825609da354f4cf3eb708b04e8a0649ea850b69fd38117`
- C · `9bb9fdebec23adc4e89ebd79e11b959fd45765e48c5772b4f21334fbfe5d91e6`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
