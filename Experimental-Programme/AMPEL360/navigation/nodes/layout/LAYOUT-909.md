[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 909 · G1

`AMPEL360/LAYOUT-909`

A rejected · B rejected · C rejected

### G1 layout

`1011000111` from R01 to R10. Ribs present · R01, R03, R04, R08, R09, R10. Mass **161.457 g**. Cost index **196.820**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.77986291 | -0.22986291 | 233.33591 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.77986291 | -0.12986291 | 233.33591 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.89684235 | -0.34684235 | 268.33630 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `75b887da9badce60c805432efc7ff814b871e7290675f5791726b9c78a74eace`
- C · `05587b0a1925748f528841a692e2ab9b96468415633f24ed789562e7dbd45288`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
