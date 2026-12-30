[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 373 · G1

`AMPEL360/LAYOUT-373`

A dominated · B dominated · C rejected

### G1 layout

`1010111010` from R01 to R10. Ribs present · R01, R03, R05, R06, R07, R09. Mass **158.792 g**. Cost index **216.088**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.50404573 | 0.04595427 | 104.47541 | 0 | — |
| B | Dominated | 0.50404573 | 0.14595427 | 104.47541 | 0 | — |
| C | Rejected | 0.57965259 | -0.02965259 | 120.14672 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 16. Layout 409 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `9212e217ebb335db8f4c7fcf4c6071222fe5215bafc4dd430ef5d131376ad2ce`
- C · `1d95916146374f6257452c83f7c3972cd19e2009fc07d53b79c569aedc0c0414`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 409 · G1](LAYOUT-409.md) · `LAYOUT-409`
