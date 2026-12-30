[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 490 · G1

`AMPEL360/LAYOUT-490`

A rejected · B rejected · C rejected

### G1 layout

`0101011110` from R01 to R10. Ribs present · R02, R04, R06, R07, R08, R09. Mass **163.605 g**. Cost index **173.216**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.47832159 | 0.07167841 | 94.86715 | 1 | access |
| B | Rejected | 0.47832159 | 0.17167841 | 94.86715 | 1 | access |
| C | Rejected | 0.55006983 | -0.00006983 | 109.09722 | 1 | tip deflection, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `6871773936c57ff5ce0e746cfcb3b7ca659bff22f3101b9201ec6d68b137d212`
- C · `399a60cac03bbf4aab6177563ca6e4f814411fb62cc5e93e6de5143ffbdac691`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
