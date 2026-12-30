[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 56 · G1

`AMPEL360/LAYOUT-56`

A rejected · B rejected · C rejected

### G1 layout

`0001110000` from R01 to R10. Ribs present · R04, R05, R06. Mass **152.638 g**. Cost index **143.588**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.94046835 | -1.39046835 | 443.46472 | 0 | tip deflection, nominal stress |
| B | Rejected | 1.94046835 | -1.29046835 | 443.46472 | 0 | tip deflection, nominal stress |
| C | Rejected | 2.23153861 | -1.68153861 | 509.98443 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `35bd5c0e9b65ff37d34da823071ee46a767732e8a878a8aacf5385db8d72bdaa`
- C · `2287ce804e10e802482c62cd9711a263a3ec16ca9a19c2479f56b9c61968b52b`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
