[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 602 · G1

`AMPEL360/LAYOUT-602`

A on the front · B on the front · C rejected

### G1 layout

`0101101001` from R01 to R10. Ribs present · R02, R04, R05, R07, R10. Mass **159.421 g**. Cost index **166.496**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | On the front | 0.52558826 | 0.02441174 | 92.80374 | 0 | — |
| B | On the front | 0.52558826 | 0.12441174 | 92.80374 | 0 | — |
| C | Rejected | 0.60442649 | -0.05442649 | 106.72430 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `[1, 1.0464465167427752]`. Number of layouts that dominate this candidate in A · 0. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `a18b03f9b69212c2ebcc54ae3c35ba798bb6bfd4f1eaaa8ac571f6ba998f8567`
- C · `1c3184a9901675a28f19ea2ccc10f672c55f80104c8965e2aea6e945fad33bdc`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`

## Incoming relationships

- [Scenario A · Reference](../scenario/SCENARIO-A.md) → includes on the front → This node · `SCENARIO-A`
- [Scenario B · Higher deflection limit](../scenario/SCENARIO-B.md) → includes on the front → This node · `SCENARIO-B`
- [Bracket 410 · G1](LAYOUT-410.md) → has as its last dominating layout → This node · `LAYOUT-410`
