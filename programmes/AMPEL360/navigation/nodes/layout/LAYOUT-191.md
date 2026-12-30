[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 191 · G1

`AMPEL360/LAYOUT-191`

A rejected · B rejected · C rejected

### G1 layout

`1111110100` from R01 to R10. Ribs present · R01, R02, R03, R04, R05, R06, R08. Mass **169.087 g**. Cost index **228.280**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.87105843 | -0.32105843 | 306.70261 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.87105843 | -0.22105843 | 306.70261 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.00171719 | -0.45171719 | 352.70800 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `2be297a23bc509a76b662f8760e37e822acbaf341de59c8e2134aac364072c43`
- C · `3b034acad8a25ca5f8bcaa6e659ba834bebbd0d88f2d66919e20c06b8b8cb048`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
