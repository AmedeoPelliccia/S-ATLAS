[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 365 · G1

`AMPEL360/LAYOUT-365`

A rejected · B rejected · C rejected

### G1 layout

`1011011010` from R01 to R10. Ribs present · R01, R03, R04, R06, R07, R09. Mass **161.119 g**. Cost index **208.100**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.49233180 | 0.05766820 | 103.61562 | 1 | access |
| B | Rejected | 0.49233180 | 0.15766820 | 103.61562 | 1 | access |
| C | Rejected | 0.56618157 | -0.01618157 | 119.15796 | 1 | tip deflection, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `8fcad3040d598d6f54cdc525b2cca6e5c8f08038e8725a9e184ffe58a6c62c55`
- C · `cb529f05d27a06ad6857004dbeb429ee6f66c36d25921c0ccc314a7e3345de60`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
