[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 400 · G1

`AMPEL360/LAYOUT-400`

A rejected · B rejected · C rejected

### G1 layout

`0000100110` from R01 to R10. Ribs present · R05, R08, R09. Mass **148.816 g**. Cost index **144.604**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.27643884 | -0.72643884 | 319.73082 | 0 | tip deflection, nominal stress |
| B | Rejected | 1.27643884 | -0.62643884 | 319.73082 | 0 | tip deflection, nominal stress |
| C | Rejected | 1.46790467 | -0.91790467 | 367.69044 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `4b6a077033a5f753e1548a45741dd558e011611a0a03a494a20ba7097ed7a185`
- C · `5bf883bbcbf4c68b1c9f731498b59896d2339ef6e9ae1525980e0d96a7223b3b`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
