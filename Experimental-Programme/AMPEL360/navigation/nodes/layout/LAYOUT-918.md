[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 918 · G1

`AMPEL360/LAYOUT-918`

A dominated · B dominated · C on the front

### G1 layout

`0110100111` from R01 to R10. Ribs present · R02, R03, R05, R08, R09, R10. Mass **161.016 g**. Cost index **190.034**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.47198239 | 0.07801761 | 85.11229 | 0 | — |
| B | Dominated | 0.47198239 | 0.17801761 | 85.11229 | 0 | — |
| C | On the front | 0.54277975 | 0.00722025 | 97.87913 | 0 | — |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `(1.1296824037349191, 1.15]`. Number of layouts that dominate this candidate in A · 24. Layout 409 is the last to dominate the candidate. It remains feasible at the lower bound. The candidate joins the front only above that bound. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `125ed8fcf13196add6707dada424f308b3dbb825d67a23c8e82420671270e7c7`
- C · `952e476f435dae0885855de4cdf23a33c259c1adfe2126b26f4098641f3f6d87`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 409 · G1](LAYOUT-409.md) · `LAYOUT-409`

## Incoming relationships

- [Scenario C · 15% higher loads](../scenario/SCENARIO-C.md) → includes on the front → This node · `SCENARIO-C`
- [Bracket 870 · G1](LAYOUT-870.md) → has as its last dominating layout → This node · `LAYOUT-870`
- [Bracket 873 · G1](LAYOUT-873.md) → has as its last dominating layout → This node · `LAYOUT-873`
