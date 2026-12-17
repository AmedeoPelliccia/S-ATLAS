[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 678 · G1

`AMPEL360/LAYOUT-678`

A dominated · B dominated · C rejected

### G1 layout

`0110010101` from R01 to R10. Ribs present · R02, R03, R06, R08, R10. Mass **160.786 g**. Cost index **158.384**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.51571962 | 0.03428038 | 87.10498 | 0 | — |
| B | Dominated | 0.51571962 | 0.13428038 | 87.10498 | 0 | — |
| C | Rejected | 0.59307756 | -0.04307756 | 100.17072 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `(1.0443187408170502, 1.066470971753105]`. Number of layouts that dominate this candidate in A · 1. Layout 681 is the last to dominate the candidate. It remains feasible at the lower bound. The candidate joins the front only above that bound. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `7ceca359f0e8a3015e4ad64071b8c2a114a702bb891441dc406805d88a50c2d0`
- C · `6ff624aa445f4f5869e88de6aadc6d8b495d8de5c5e0df9c24b259cbca0da3b3`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 681 · G1](LAYOUT-681.md) · `LAYOUT-681`
