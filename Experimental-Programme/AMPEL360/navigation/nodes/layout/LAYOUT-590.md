[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 590 · G1

`AMPEL360/LAYOUT-590`

A rejected · B rejected · C rejected

### G1 layout

`0111001001` from R01 to R10. Ribs present · R02, R03, R04, R07, R10. Mass **159.903 g**. Cost index **173.810**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.83377151 | -0.28377151 | 239.69663 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.83377151 | -0.18377151 | 239.69663 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.95883724 | -0.40883724 | 275.65112 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `2d935bd8a789ff0ab0e1c0f006ef887795d40ce73f66e4d6711853b474940824`
- C · `d606c5600b32566afb519d551d32a65806be3eb550b107a99a2dbd7f816587ba`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
