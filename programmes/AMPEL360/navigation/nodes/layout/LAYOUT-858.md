[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 858 · G1

`AMPEL360/LAYOUT-858`

A dominated · B dominated · C rejected

### G1 layout

`0101101011` from R01 to R10. Ribs present · R02, R04, R05, R07, R09, R10. Mass **161.350 g**. Cost index **183.751**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.48924286 | 0.06075714 | 92.48787 | 0 | — |
| B | Dominated | 0.48924286 | 0.16075714 | 92.48787 | 0 | — |
| C | Rejected | 0.56262929 | -0.01262929 | 106.36105 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `(1.1157571622283142, 1.1241860600251792]`. Number of layouts that dominate this candidate in A · 22. Layout 410 is the last to dominate the candidate. It remains feasible at the lower bound. The candidate joins the front only above that bound. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `658b9822a62b1edf058db96338d4cd7df830d9ad052c1e6cce12617bf52f68de`
- C · `04e18a069d95e167b88c50ed242621a683995ba635a6912e85adcefd1f637871`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 410 · G1](LAYOUT-410.md) · `LAYOUT-410`
