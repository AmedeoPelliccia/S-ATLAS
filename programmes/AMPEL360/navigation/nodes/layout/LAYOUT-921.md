[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 921 · G1

`AMPEL360/LAYOUT-921`

A dominated · B dominated · C on the front

### G1 layout

`1001100111` from R01 to R10. Ribs present · R01, R04, R05, R08, R09, R10. Mass **160.974 g**. Cost index **194.506**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.45836353 | 0.09163647 | 90.52885 | 0 | — |
| B | Dominated | 0.45836353 | 0.19163647 | 90.52885 | 0 | — |
| C | On the front | 0.52711806 | 0.02288194 | 104.10818 | 0 | — |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `(1.1464004915395756, 1.15]`. Number of layouts that dominate this candidate in A · 29. Layout 933 is the last to dominate the candidate. It remains feasible at the lower bound. The candidate joins the front only above that bound. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `989c1e23acbb1c56ae2369d0aacf3cd4e22a4de0663c1fb1e1272c1a5461d995`
- C · `48a443a4f5eae53f8e25c09d955c89d9799c3ef35f8d261e8e1e2f2057cc001c`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 933 · G1](LAYOUT-933.md) · `LAYOUT-933`

## Incoming relationships

- [Scenario C · 15% higher loads](../scenario/SCENARIO-C.md) → includes on the front → This node · `SCENARIO-C`
- [Bracket 347 · G1](LAYOUT-347.md) → has as its last dominating layout → This node · `LAYOUT-347`
- [Bracket 359 · G1](LAYOUT-359.md) → has as its last dominating layout → This node · `LAYOUT-359`
- [Bracket 407 · G1](LAYOUT-407.md) → has as its last dominating layout → This node · `LAYOUT-407`
- [Bracket 411 · G1](LAYOUT-411.md) → has as its last dominating layout → This node · `LAYOUT-411`
- [Bracket 423 · G1](LAYOUT-423.md) → has as its last dominating layout → This node · `LAYOUT-423`
- [Bracket 438 · G1](LAYOUT-438.md) → has as its last dominating layout → This node · `LAYOUT-438`
- [Bracket 441 · G1](LAYOUT-441.md) → has as its last dominating layout → This node · `LAYOUT-441`
- [Bracket 599 · G1](LAYOUT-599.md) → has as its last dominating layout → This node · `LAYOUT-599`
- [Bracket 603 · G1](LAYOUT-603.md) → has as its last dominating layout → This node · `LAYOUT-603`
- [Bracket 615 · G1](LAYOUT-615.md) → has as its last dominating layout → This node · `LAYOUT-615`
- [Bracket 630 · G1](LAYOUT-630.md) → has as its last dominating layout → This node · `LAYOUT-630`
- [Bracket 633 · G1](LAYOUT-633.md) → has as its last dominating layout → This node · `LAYOUT-633`
- [Bracket 663 · G1](LAYOUT-663.md) → has as its last dominating layout → This node · `LAYOUT-663`
- [Bracket 693 · G1](LAYOUT-693.md) → has as its last dominating layout → This node · `LAYOUT-693`
- [Bracket 855 · G1](LAYOUT-855.md) → has as its last dominating layout → This node · `LAYOUT-855`
- [Bracket 885 · G1](LAYOUT-885.md) → has as its last dominating layout → This node · `LAYOUT-885`
- [Bracket 886 · G1](LAYOUT-886.md) → has as its last dominating layout → This node · `LAYOUT-886`
- [Bracket 889 · G1](LAYOUT-889.md) → has as its last dominating layout → This node · `LAYOUT-889`
- [Bracket 890 · G1](LAYOUT-890.md) → has as its last dominating layout → This node · `LAYOUT-890`
- [Bracket 949 · G1](LAYOUT-949.md) → has as its last dominating layout → This node · `LAYOUT-949`
- [Bracket 950 · G1](LAYOUT-950.md) → has as its last dominating layout → This node · `LAYOUT-950`
- [Bracket 953 · G1](LAYOUT-953.md) → has as its last dominating layout → This node · `LAYOUT-953`
- [933 → 921 · Change in Pareto front membership](../review/REVIEW-921.md) → reassesses → This node · `REVIEW-921`
