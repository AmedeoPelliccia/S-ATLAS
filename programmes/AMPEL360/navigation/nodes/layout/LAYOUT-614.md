[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 614 · G1

`AMPEL360/LAYOUT-614`

A dominated · B dominated · C rejected

### G1 layout

`0110011001` from R01 to R10. Ribs present · R02, R03, R06, R07, R10. Mass **159.275 g**. Cost index **173.402**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.49965223 | 0.05034777 | 88.84931 | 0 | — |
| B | Dominated | 0.49965223 | 0.15034777 | 88.84931 | 0 | — |
| C | Rejected | 0.57460006 | -0.02460006 | 102.17670 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `(1.0779396917899948, 1.1007656307805875]`. Number of layouts that dominate this candidate in A · 4. Layout 617 is the last to dominate the candidate. It remains feasible at the lower bound. The candidate joins the front only above that bound. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `11c8d5ba7b66643edd8fb673d83b2b7071f516841a390278381b73b7707ed18a`
- C · `e36ac2d9fd20f7dfb73a38605433b17887271ea19590104877ecd67c676aab14`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 617 · G1](LAYOUT-617.md) · `LAYOUT-617`
