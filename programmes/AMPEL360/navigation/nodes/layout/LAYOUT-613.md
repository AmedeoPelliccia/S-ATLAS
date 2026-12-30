[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 613 · G1

`AMPEL360/LAYOUT-613`

A dominated · B dominated · C rejected

### G1 layout

`1010011001` from R01 to R10. Ribs present · R01, R03, R06, R07, R10. Mass **157.388 g**. Cost index **186.675**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.51405665 | 0.03594335 | 97.06565 | 0 | — |
| B | Dominated | 0.51405665 | 0.13594335 | 97.06565 | 0 | — |
| C | Rejected | 0.59116514 | -0.04116514 | 111.62550 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `(1.0241120881669752, 1.0699209992181165]`. Number of layouts that dominate this candidate in A · 2. Layout 661 is the last to dominate the candidate. It remains feasible at the lower bound. The candidate joins the front only above that bound. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `015e5643b4b266bd26751ac9e92d08cb213028e6fd596355ef4248b98d94d609`
- C · `4316568d3b42a88cca71ab5bc1f0ca8d3b5f9fccee50677cd9156704dec81ca1`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 661 · G1](LAYOUT-661.md) · `LAYOUT-661`
