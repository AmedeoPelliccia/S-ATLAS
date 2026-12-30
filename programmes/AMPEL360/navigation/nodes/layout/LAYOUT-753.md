[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 753 · G1

`AMPEL360/LAYOUT-753`

A rejected · B rejected · C rejected

### G1 layout

`1000111101` from R01 to R10. Ribs present · R01, R05, R06, R07, R08, R10. Mass **160.792 g**. Cost index **197.888**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.77258134 | -0.22258134 | 242.87425 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.77258134 | -0.12258134 | 242.87425 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.88846854 | -0.33846854 | 279.30538 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `6b63d53b46059920e6afd03d7d115331fc65ca0d0397cb75f3276196071813ec`
- C · `dbe2715dabf6a9d27f4b2a64f5fc4366683ecc686f1ca1e7c6f89e9764ebf739`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
