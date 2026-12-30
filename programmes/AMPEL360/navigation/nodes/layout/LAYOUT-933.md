[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 933 · G1

`AMPEL360/LAYOUT-933`

A dominated · B dominated · C rejected

### G1 layout

`1010010111` from R01 to R10. Ribs present · R01, R03, R06, R08, R09, R10. Mass **160.829 g**. Cost index **191.412**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.47976253 | 0.07023747 | 96.98540 | 0 | — |
| B | Dominated | 0.47976253 | 0.17023747 | 96.98540 | 0 | — |
| C | Rejected | 0.55172691 | -0.00172691 | 111.53321 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `(1.1296824037349191, 1.1464004915395756]`. Number of layouts that dominate this candidate in A · 24. Layout 409 is the last to dominate the candidate. It remains feasible at the lower bound. The candidate joins the front only above that bound. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `b9b5c5cdec35610ebc0682bcaa8f8d5da273116bee25088a925ce768c383b380`
- C · `32aafa8620a48caa048d85db3571a39e2c7eb1b2b2cf7ced67fe2e1d564966ca`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 409 · G1](LAYOUT-409.md) · `LAYOUT-409`

## Incoming relationships

- [Bracket 921 · G1](LAYOUT-921.md) → has as its last dominating layout → This node · `LAYOUT-921`
- [933 → 921 · Change in Pareto front membership](../review/REVIEW-921.md) → compares → This node · `REVIEW-921`
