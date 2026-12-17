[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 428 · G1

`AMPEL360/LAYOUT-428`

A rejected · B rejected · C rejected

### G1 layout

`0011010110` from R01 to R10. Ribs present · R03, R04, R06, R08, R09. Mass **158.936 g**. Cost index **169.181**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 0.59720720 | -0.04720720 | 235.68394 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 0.59720720 | 0.05279280 | 235.68394 | 1 | nominal stress, access |
| C | Rejected | 0.68678828 | -0.13678828 | 271.03653 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `9a63f2d3a078b9991e9e173485359e94741b43d1fa43ddb7b803fbfdaccde5ab`
- C · `7dbb3d24d26f34c1d18e0b4921a51976ede334d31f38999be4fa84e06ccebd6e`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
