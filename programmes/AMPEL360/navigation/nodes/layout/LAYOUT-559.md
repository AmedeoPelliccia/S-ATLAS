[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 559 · G1

`AMPEL360/LAYOUT-559`

A rejected · B rejected · C rejected

### G1 layout

`1111010001` from R01 to R10. Ribs present · R01, R02, R03, R04, R06, R10. Mass **165.727 g**. Cost index **198.095**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.87221999 | -0.32221999 | 237.09810 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.87221999 | -0.22221999 | 237.09810 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.00305299 | -0.45305299 | 272.66282 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `fae52e367d00628a091077b827e5e2777323f9af2abd8bedffac9b605f669988`
- C · `a40eb8a0e7fc3183c7004a214b58964590fd221c59bf4b5a32d59fced9ffc514`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
