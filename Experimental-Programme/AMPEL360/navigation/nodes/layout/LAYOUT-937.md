[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 937 · G1

`AMPEL360/LAYOUT-937`

A dominated · B dominated · C on the front

### G1 layout

`1001010111` from R01 to R10. Ribs present · R01, R04, R06, R08, R09, R10. Mass **162.674 g**. Cost index **177.611**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.47611417 | 0.07388583 | 88.45862 | 0 | — |
| B | Dominated | 0.47611417 | 0.17388583 | 88.45862 | 0 | — |
| C | On the front | 0.54753129 | 0.00246871 | 101.72741 | 0 | — |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `(1.1157571622283142, 1.15]`. Number of layouts that dominate this candidate in A · 17. Layout 410 is the last to dominate the candidate. It remains feasible at the lower bound. The candidate joins the front only above that bound. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `fd8df0384ed8f5a617865b1dbfcac0651b58b0432e127c703bc51f7bf0137d20`
- C · `38eb355d5f1a1390d9147ff5a8fdc4cca7d7da93a7345d88db52fc7d53e51a1e`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 410 · G1](LAYOUT-410.md) · `LAYOUT-410`

## Incoming relationships

- [Scenario C · 15% higher loads](../scenario/SCENARIO-C.md) → includes on the front → This node · `SCENARIO-C`
- [Bracket 934 · G1](LAYOUT-934.md) → has as its last dominating layout → This node · `LAYOUT-934`
