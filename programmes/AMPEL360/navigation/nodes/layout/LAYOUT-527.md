[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 527 · G1

`AMPEL360/LAYOUT-527`

A rejected · B rejected · C rejected

### G1 layout

`1111000001` from R01 to R10. Ribs present · R01, R02, R03, R04, R10. Mass **161.222 g**. Cost index **187.667**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Rejected | 1.68731484 | -1.13731484 | 389.70783 | 1 | tip deflection, nominal stress, access |
| B | Rejected | 1.68731484 | -1.03731484 | 389.70783 | 1 | tip deflection, nominal stress, access |
| C | Rejected | 1.94041207 | -1.39041207 | 448.16401 | 1 | tip deflection, nominal stress, access |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

Scenario A already excludes this layout. Under the same constraints, increasing all loads proportionally cannot make it feasible. The revised limit in B requires a separate assessment.

### SHA-256 hashes of the responses

- A and B · `72ce6a7f40fd41eed3e868ed07f84d6e68e6b9c269c95894e4982a5529f65643`
- C · `bef8c2eac5981a8f532b594e72bb03253b33f1569921dd9bdb71fa6399ad2715`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
