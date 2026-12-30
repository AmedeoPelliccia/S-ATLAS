[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 717 · G1

`AMPEL360/LAYOUT-717`

A rejected · B rejected · C rejected

### G1 layout

`1011001101` from R01 to R10. Ribs present · R01, R03, R04, R07, R08, R10. Mass **161.903 g**. Cost index **200.110**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.75920317 | -0.20920317 | 232.06028 | 2 | tip deflection, nominal stress, access |
| B | Rejected | 0.75920317 | -0.10920317 | 232.06028 | 2 | tip deflection, nominal stress, access |
| C | Rejected | 0.87308365 | -0.32308365 | 266.86933 | 2 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `13156e21bb0819331572f34d37a2c34cdb7a41f90a12a1cd0bd06675af6bb965`
- C · `d1553619a73f5e147ee663dfcd2ceed34fdaaf89e6b8c348d77cb2e942d69181`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
