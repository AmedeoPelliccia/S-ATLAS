[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 733 · G1

`AMPEL360/LAYOUT-733`

A rejected · B rejected · C rejected

### G1 layout

`1011101101` from R01 to R10. Ribs present · R01, R03, R04, R05, R07, R08, R10. Mass **164.708 g**. Cost index **224.933**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.45962637 | 0.09037363 | 91.96915 | 2 | access |
| B | Rejected | 0.45962637 | 0.19037363 | 91.96915 | 2 | access |
| C | Rejected | 0.52857033 | 0.02142967 | 105.76452 | 2 | access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `554f5d1cb37374568eeb061153b358d5ea196f5f747cf5d173e876b480664c17`
- C · `cdfb482c3c978cdcada72cabf4026a00537f5b5f6c28a6e18734e2bf25f54443`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
