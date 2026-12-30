[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 409 · G1

`AMPEL360/LAYOUT-409`

A dominated · B dominated · C rejected

### G1 layout

`1001100110` from R01 to R10. Ribs present · R01, R04, R05, R08, R09. Mass **157.643 g**. Cost index **185.341**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.48686250 | 0.06313750 | 96.11740 | 0 | — |
| B | Dominated | 0.48686250 | 0.16313750 | 96.11740 | 0 | — |
| C | Rejected | 0.55989188 | -0.00989188 | 110.53501 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `(1.0814456756893756, 1.1296824037349191]`. Number of layouts that dominate this candidate in A · 4. Layout 421 is the last to dominate the candidate. It remains feasible at the lower bound. The candidate joins the front only above that bound. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `6d79b0d2986776bcf38db4bdd0bfaecc04927b46de1ab9d5caba191311527542`
- C · `c2200e89aca5574e548245ff088b69b222fbc05cb204f0b6c92125a77b26d0b0`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 421 · G1](LAYOUT-421.md) · `LAYOUT-421`

## Incoming relationships

- [Bracket 373 · G1](LAYOUT-373.md) → has as its last dominating layout → This node · `LAYOUT-373`
- [Bracket 378 · G1](LAYOUT-378.md) → has as its last dominating layout → This node · `LAYOUT-378`
- [Bracket 854 · G1](LAYOUT-854.md) → has as its last dominating layout → This node · `LAYOUT-854`
- [Bracket 857 · G1](LAYOUT-857.md) → has as its last dominating layout → This node · `LAYOUT-857`
- [Bracket 869 · G1](LAYOUT-869.md) → has as its last dominating layout → This node · `LAYOUT-869`
- [Bracket 917 · G1](LAYOUT-917.md) → has as its last dominating layout → This node · `LAYOUT-917`
- [Bracket 918 · G1](LAYOUT-918.md) → has as its last dominating layout → This node · `LAYOUT-918`
- [Bracket 933 · G1](LAYOUT-933.md) → has as its last dominating layout → This node · `LAYOUT-933`
