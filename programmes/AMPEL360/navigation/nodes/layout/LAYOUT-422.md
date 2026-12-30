[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 422 · G1

`AMPEL360/LAYOUT-422`

A dominated · B dominated · C rejected

### G1 layout

`0110010110` from R01 to R10. Ribs present · R02, R03, R06, R08, R09. Mass **159.384 g**. Cost index **168.973**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.49393975 | 0.05606025 | 99.15941 | 0 | — |
| B | Dominated | 0.49393975 | 0.15606025 | 99.15941 | 0 | — |
| C | Rejected | 0.56803071 | -0.01803071 | 114.03332 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `(1.0892542986566243, 1.1134961343798708]`. Number of layouts that dominate this candidate in A · 1. Layout 425 is the last to dominate the candidate. It remains feasible at the lower bound. The candidate joins the front only above that bound. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `2051bf8c4348b3017dd3d0a5514270c6ce3b234cb01e1dbb5dce37f7e1127bf1`
- C · `3020b14e06b08ab3bb637cf789bbc2da027066ad749b4d93e4b6cabeda7a3540`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 425 · G1](LAYOUT-425.md) · `LAYOUT-425`
