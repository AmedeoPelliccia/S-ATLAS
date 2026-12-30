[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 869 · G1

`AMPEL360/LAYOUT-869`

A dominated · B dominated · C on the front

### G1 layout

`1010011011` from R01 to R10. Ribs present · R01, R03, R06, R07, R09, R10. Mass **159.318 g**. Cost index **203.929**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.47773877 | 0.07226123 | 97.02007 | 0 | — |
| B | Dominated | 0.47773877 | 0.17226123 | 97.02007 | 0 | — |
| C | On the front | 0.54939959 | 0.00060041 | 111.57308 | 0 | — |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `(1.1296824037349191, 1.15]`. Number of layouts that dominate this candidate in A · 21. Layout 409 is the last to dominate the candidate. It remains feasible at the lower bound. The candidate joins the front only above that bound. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `3aa1cf758468220c413282825c9277ab602b13564c77bfcc5a3035545d868f3e`
- C · `bc2367b619a5b5ea4fee9ccb4c4ce954396de556ccb6cd990d3da6a4c73a5089`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 409 · G1](LAYOUT-409.md) · `LAYOUT-409`

## Incoming relationships

- [Scenario C · 15% higher loads](../scenario/SCENARIO-C.md) → includes on the front → This node · `SCENARIO-C`
- [Bracket 343 · G1](LAYOUT-343.md) → has as its last dominating layout → This node · `LAYOUT-343`
- [Bracket 377 · G1](LAYOUT-377.md) → has as its last dominating layout → This node · `LAYOUT-377`
- [Bracket 437 · G1](LAYOUT-437.md) → has as its last dominating layout → This node · `LAYOUT-437`
- [Bracket 629 · G1](LAYOUT-629.md) → has as its last dominating layout → This node · `LAYOUT-629`
