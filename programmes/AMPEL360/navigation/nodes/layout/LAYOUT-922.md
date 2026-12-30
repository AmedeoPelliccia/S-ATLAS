[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 922 · G1

`AMPEL360/LAYOUT-922`

A dominated · B dominated · C on the front

### G1 layout

`0101100111` from R01 to R10. Ribs present · R02, R04, R05, R08, R09, R10. Mass **162.861 g**. Cost index **176.233**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.46441898 | 0.08558102 | 92.51870 | 0 | — |
| B | Dominated | 0.46441898 | 0.18558102 | 92.51870 | 0 | — |
| C | On the front | 0.53408183 | 0.01591817 | 106.39651 | 0 | — |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `(1.1157571622283142, 1.15]`. Number of layouts that dominate this candidate in A · 17. Layout 410 is the last to dominate the candidate. It remains feasible at the lower bound. The candidate joins the front only above that bound. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `5dcd9809e9ef9dfcf846ea8e4c9e1d965b9a5b37b8fa4611defd106f7f383f5d`
- C · `a9193e5000fe776c5076bec2c23547b3305593388996959736cf850063dd7dbe`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 410 · G1](LAYOUT-410.md) · `LAYOUT-410`

## Incoming relationships

- [Scenario C · 15% higher loads](../scenario/SCENARIO-C.md) → includes on the front → This node · `SCENARIO-C`
- [Bracket 427 · G1](LAYOUT-427.md) → has as its last dominating layout → This node · `LAYOUT-427`
- [Bracket 442 · G1](LAYOUT-442.md) → has as its last dominating layout → This node · `LAYOUT-442`
- [Bracket 619 · G1](LAYOUT-619.md) → has as its last dominating layout → This node · `LAYOUT-619`
- [Bracket 634 · G1](LAYOUT-634.md) → has as its last dominating layout → This node · `LAYOUT-634`
- [Bracket 667 · G1](LAYOUT-667.md) → has as its last dominating layout → This node · `LAYOUT-667`
- [Bracket 679 · G1](LAYOUT-679.md) → has as its last dominating layout → This node · `LAYOUT-679`
- [Bracket 694 · G1](LAYOUT-694.md) → has as its last dominating layout → This node · `LAYOUT-694`
- [Bracket 697 · G1](LAYOUT-697.md) → has as its last dominating layout → This node · `LAYOUT-697`
- [Bracket 954 · G1](LAYOUT-954.md) → has as its last dominating layout → This node · `LAYOUT-954`
