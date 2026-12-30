[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 665 · G1

`AMPEL360/LAYOUT-665`

A dominated · B dominated · C rejected

### G1 layout

`1001100101` from R01 to R10. Ribs present · R01, R04, R05, R08, R10. Mass **159.045 g**. Cost index **174.752**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.50813269 | 0.04186731 | 90.51439 | 0 | — |
| B | Dominated | 0.50813269 | 0.14186731 | 90.51439 | 0 | — |
| C | Rejected | 0.58435259 | -0.03435259 | 104.09155 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `(1.0371401983446873, 1.082394452071229]`. Number of layouts that dominate this candidate in A · 2. Layout 677 is the last to dominate the candidate. It remains feasible at the lower bound. The candidate joins the front only above that bound. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `5b704282719a8aa8d458a0d66a61e663166a799783f4c991de1ffcacff294875`
- C · `0c6ae5607c17d8bbf2295bc868d02a05f3efd6904fbe0ef65bd723233796f090`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 677 · G1](LAYOUT-677.md) · `LAYOUT-677`
