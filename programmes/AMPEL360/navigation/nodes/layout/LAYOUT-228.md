[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 228 · G1

`AMPEL360/LAYOUT-228`

A rejected · B rejected · C rejected

### G1 layout

`0010011100` from R01 to R10. Ribs present · R03, R06, R07, R08. Mass **154.249 g**. Cost index **163.135**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.00464399 | -0.45464399 | 296.04685 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.00464399 | -0.35464399 | 296.04685 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.15534059 | -0.60534059 | 340.45388 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `e5dcd83772e06a5de1acc80f98584b261c3669ef76443f45562e74f052e157f5`
- C · `cc776f53ea7b5b028e68aad22f2c9398da3d4aec7c99f2f799e136c8c2573c9f`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
