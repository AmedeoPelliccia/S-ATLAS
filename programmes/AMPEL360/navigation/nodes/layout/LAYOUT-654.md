[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 654 · G1

`AMPEL360/LAYOUT-654`

A rejected · B rejected · C rejected

### G1 layout

`0111000101` from R01 to R10. Ribs present · R02, R03, R04, R08, R10. Mass **161.414 g**. Cost index **161.292**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.82652086 | -0.27652086 | 233.43624 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.82652086 | -0.17652086 | 233.43624 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 0.95049898 | -0.40049898 | 268.45167 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `0be90b43f4141d582c2cdf51d453b1a7393e73286d62c94f05120aed7f045786`
- C · `17dfdd62a815f071932daf0bf80791963246e7a146a9e65d869b1c4744cf01c8`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
