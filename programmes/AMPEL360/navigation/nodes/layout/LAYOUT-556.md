[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 556 · G1

`AMPEL360/LAYOUT-556`

A rejected · B rejected · C rejected

### G1 layout

`0011010001` from R01 to R10. Ribs present · R03, R04, R06, R10. Mass **156.451 g**. Cost index **152.066**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.01303910 | -0.46303910 | 238.39797 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.01303910 | -0.36303910 | 238.39797 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.16499496 | -0.61499496 | 274.15767 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `327b59c46adf4ae2226d9241d882dccbfcee5930c161760fdd3184b30812616b`
- C · `d9c34b401c3e89d8301ff3ccbd0c5f34795a9e7d1aba6c3acea9d554c9552c5f`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
