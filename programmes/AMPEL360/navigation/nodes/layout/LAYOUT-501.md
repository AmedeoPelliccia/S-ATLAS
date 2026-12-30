[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 501 · G1

`AMPEL360/LAYOUT-501`

A rejected · B rejected · C rejected

### G1 layout

`1010111110` from R01 to R10. Ribs present · R01, R03, R05, R06, R07, R08, R09. Mass **162.678 g**. Cost index **231.614**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.45584820 | 0.09415180 | 95.53215 | 1 | access |
| B | Rejected | 0.45584820 | 0.19415180 | 95.53215 | 1 | access |
| C | Rejected | 0.52422543 | 0.02577457 | 109.86198 | 1 | access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `e206c63228d792cac4f46a867954fe4d11965f0a794b38d8c4b036a18277b67b`
- C · `2e3f8cd7d700e8621e5e22cc379159196838a0b279c44a02a336eb36f1c548d6`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
