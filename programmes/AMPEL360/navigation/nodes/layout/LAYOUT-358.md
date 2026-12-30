[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 358 · G1

`AMPEL360/LAYOUT-358`

A dominated · B dominated · C rejected

### G1 layout

`0110011010` from R01 to R10. Ribs present · R02, R03, R06, R07, R09. Mass **157.873 g**. Cost index **178.991**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.50604431 | 0.04395569 | 104.06390 | 0 | — |
| B | Dominated | 0.50604431 | 0.14395569 | 104.06390 | 0 | — |
| C | Rejected | 0.58195096 | -0.03195096 | 119.67348 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `(1.064151214800569, 1.0868613473784985]`. Number of layouts that dominate this candidate in A · 1. Layout 361 is the last to dominate the candidate. It remains feasible at the lower bound. The candidate joins the front only above that bound. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `8331ad0a2b25a53667d57412becf81c4f08306316546168406ba68cd7c93f2db`
- C · `8362772bde153632209c157a129f7a026d9bd6c04ceb47e0455e84e29c02f12f`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 361 · G1](LAYOUT-361.md) · `LAYOUT-361`
