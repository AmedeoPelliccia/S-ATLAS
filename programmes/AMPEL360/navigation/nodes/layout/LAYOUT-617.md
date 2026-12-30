[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 617 · G1

`AMPEL360/LAYOUT-617`

A dominated · B dominated · C rejected

### G1 layout

`1001011001` from R01 to R10. Ribs present · R01, R04, R06, R07, R10. Mass **159.233 g**. Cost index **172.875**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.51023263 | 0.03976737 | 90.47458 | 0 | — |
| B | Dominated | 0.51023263 | 0.13976737 | 90.47458 | 0 | — |
| C | Rejected | 0.58676752 | -0.03676752 | 104.04577 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `(1.0540043169250195, 1.0779396917899948]`. Number of layouts that dominate this candidate in A · 3. Layout 662 is the last to dominate the candidate. It remains feasible at the lower bound. The candidate joins the front only above that bound. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `f64403e8e85129a449339496ce66b57cb1a976ebfa741a8bb67d658413954b08`
- C · `e15a2386189ccc31a1cc0bd7d3935c4637de5c4117da083c23517a76c62ecdc4`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 662 · G1](LAYOUT-662.md) · `LAYOUT-662`

## Incoming relationships

- [Bracket 614 · G1](LAYOUT-614.md) → has as its last dominating layout → This node · `LAYOUT-614`
