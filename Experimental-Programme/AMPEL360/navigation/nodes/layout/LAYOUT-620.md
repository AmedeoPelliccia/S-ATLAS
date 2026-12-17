[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 620 · G1

`AMPEL360/LAYOUT-620`

A rejected · B rejected · C rejected

### G1 layout

`0011011001` from R01 to R10. Ribs present · R03, R04, R06, R07, R10. Mass **158.827 g**. Cost index **173.610**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.60363683 | -0.05363683 | 236.12751 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.60363683 | 0.04636317 | 236.12751 | 1 | nominal stress, access |
| C | Rejected | 0.69418236 | -0.14418236 | 271.54663 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `252fdcfcd936ed2339d726418a13bdc6147ab1451db16b65ac07a489585f92ee`
- C · `49e3c8729a77497ea2dc81d9938c5c2e700caef9725c674e0f31f5c48cf3fd3a`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
