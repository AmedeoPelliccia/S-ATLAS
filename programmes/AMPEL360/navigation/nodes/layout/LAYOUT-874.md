[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 874 · G1

`AMPEL360/LAYOUT-874`

A dominated · B dominated · C rejected

### G1 layout

`0101011011` from R01 to R10. Ribs present · R02, R04, R06, R07, R09, R10. Mass **163.049 g**. Cost index **171.855**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.48051247 | 0.06948753 | 90.08074 | 0 | — |
| B | Dominated | 0.48051247 | 0.16948753 | 90.08074 | 0 | — |
| C | Rejected | 0.55258934 | -0.00258934 | 103.59285 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `(1.1157571622283142, 1.1446112963684436]`. Number of layouts that dominate this candidate in A · 13. Layout 410 is the last to dominate the candidate. It remains feasible at the lower bound. The candidate joins the front only above that bound. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `bec79ac5ef7747364e517e6e874f365949489919617242258170c121e28d12c8`
- C · `aad597238dd7ef4a4cc433efc24622903b2ba719a571c7caaef929907839c034`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 410 · G1](LAYOUT-410.md) · `LAYOUT-410`

## Incoming relationships

- [Bracket 683 · G1](LAYOUT-683.md) → has as its last dominating layout → This node · `LAYOUT-683`
