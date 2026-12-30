[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 410 · G1

`AMPEL360/LAYOUT-410`

A dominated · B dominated · C rejected

### G1 layout

`0101100110` from R01 to R10. Ribs present · R02, R04, R05, R08, R09. Mass **159.530 g**. Cost index **167.068**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.49293880 | 0.05706120 | 96.17794 | 0 | — |
| B | Dominated | 0.49293880 | 0.15706120 | 96.17794 | 0 | — |
| C | Rejected | 0.56687962 | -0.01687962 | 110.60463 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `(1.0464465167427752, 1.1157571622283142]`. Number of layouts that dominate this candidate in A · 1. Layout 602 is the last to dominate the candidate. It remains feasible at the lower bound. The candidate joins the front only above that bound. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `2fb096deae5aa5ea20acf9d1dd4be6b53240406fd2bc9bf6715519276d5ced4a`
- C · `2582d23b9c69eabe4ae33106f089f16dbd98a8297ded619689dda02759b3005e`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 602 · G1](LAYOUT-602.md) · `LAYOUT-602`

## Incoming relationships

- [Bracket 858 · G1](LAYOUT-858.md) → has as its last dominating layout → This node · `LAYOUT-858`
- [Bracket 874 · G1](LAYOUT-874.md) → has as its last dominating layout → This node · `LAYOUT-874`
- [Bracket 922 · G1](LAYOUT-922.md) → has as its last dominating layout → This node · `LAYOUT-922`
- [Bracket 937 · G1](LAYOUT-937.md) → has as its last dominating layout → This node · `LAYOUT-937`
