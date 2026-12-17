[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 374 · G1

`AMPEL360/LAYOUT-374`

A dominated · B dominated · C rejected

### G1 layout

`0110111010` from R01 to R10. Ribs present · R02, R03, R05, R06, R07, R09. Mass **160.678 g**. Cost index **202.814**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.48949747 | 0.06050253 | 104.51582 | 0 | — |
| B | Dominated | 0.48949747 | 0.16050253 | 104.51582 | 0 | — |
| C | Rejected | 0.56292209 | -0.01292209 | 120.19320 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 27. Layout 857 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `27a137accac4f563a411a8d94714a15e0f2d7d55c8469e07b786e0d3030c4802`
- C · `b6906f470b20dc12255789a396a0c7c7407de99cf48b2e01a14c5623f84484c2`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 857 · G1](LAYOUT-857.md) · `LAYOUT-857`
