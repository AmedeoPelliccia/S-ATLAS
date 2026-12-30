[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 857 · G1

`AMPEL360/LAYOUT-857`

A dominated · B dominated · C rejected

### G1 layout

`1001101011` from R01 to R10. Ribs present · R01, R04, R05, R07, R09, R10. Mass **159.463 g**. Cost index **202.024**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.48301343 | 0.06698657 | 90.38750 | 0 | — |
| B | Dominated | 0.48301343 | 0.16698657 | 90.38750 | 0 | — |
| C | Rejected | 0.55546545 | -0.00546545 | 103.94562 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `(1.1296824037349191, 1.1386846917844329]`. Number of layouts that dominate this candidate in A · 23. Layout 409 is the last to dominate the candidate. It remains feasible at the lower bound. The candidate joins the front only above that bound. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `b806bde7e4e5c34632047294678c4b52f9ee6cef97a3ce29e8ab6ee404f9fdd7`
- C · `2973feeac1038019fad681d1bf4c82d27cdf12365ecc45673d8a923f3f227f02`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 409 · G1](LAYOUT-409.md) · `LAYOUT-409`

## Incoming relationships

- [Bracket 374 · G1](LAYOUT-374.md) → has as its last dominating layout → This node · `LAYOUT-374`
