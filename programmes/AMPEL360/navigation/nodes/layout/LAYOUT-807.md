[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 807 · G1

`AMPEL360/LAYOUT-807`

A rejected · B rejected · C rejected

### G1 layout

`1110010011` from R01 to R10. Ribs present · R01, R02, R03, R06, R09, R10. Mass **162.523 g**. Cost index **199.513**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.81153639 | -0.26153639 | 240.80942 | 0 | tip deflection, nominal stress |
| B | Rejected | 0.81153639 | -0.16153639 | 240.80942 | 0 | tip deflection, nominal stress |
| C | Rejected | 0.93326685 | -0.38326685 | 276.93083 | 0 | tip deflection, nominal stress |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `cfa0091bc49ed42b21b4b0f15c7511d24880eeb47d544f99eee771425657f445`
- C · `7aadbb8a0fa38cc3ed09111885fe49a502e7181d861c5f081eb1742588171ce3`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
