[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 406 · G1

`AMPEL360/LAYOUT-406`

A dominated · B dominated · C rejected

### G1 layout

`0110100110` from R01 to R10. Ribs present · R02, R03, R05, R08, R09. Mass **157.685 g**. Cost index **180.868**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.50032023 | 0.04967977 | 96.25017 | 0 | — |
| B | Dominated | 0.50032023 | 0.14967977 | 96.25017 | 0 | — |
| C | Rejected | 0.57536826 | -0.02536826 | 110.68769 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `(1.0306169502164837, 1.0992959531217197]`. Number of layouts that dominate this candidate in A · 1. Layout 598 is the last to dominate the candidate. It remains feasible at the lower bound. The candidate joins the front only above that bound. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `c7c9831e10068e7311fbf5ac39c359cf1f7d6ac1a51ace536bc8e5b9422e6377`
- C · `0993b1f75e19d6f09ffe4049dacc1e99658592f56628cf66ab321900fa23f8c6`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 598 · G1](LAYOUT-598.md) · `LAYOUT-598`
