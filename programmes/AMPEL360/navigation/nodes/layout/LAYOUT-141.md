[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 141 · G1

`AMPEL360/LAYOUT-141`

A rejected · B rejected · C rejected

### G1 layout

`1011000100` from R01 to R10. Ribs present · R01, R03, R04, R08. Mass **156.196 g**. Cost index **171.901**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.20246091 | -0.65246091 | 298.63671 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.20246091 | -0.55246091 | 298.63671 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.38283005 | -0.83283005 | 343.43222 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `763092b63fa0e80d8ba35ca6856bacb5f75815a39a3bbe427377ed3eed790dcd`
- C · `3d755e4f3d521b120a1aa04ce2de600105d62ba42ad56e6e04600b02dab4e958`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
