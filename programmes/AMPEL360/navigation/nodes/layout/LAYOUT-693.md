[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 693 · G1

`AMPEL360/LAYOUT-693`

A dominated · B dominated · C rejected

### G1 layout

`1010110101` from R01 to R10. Ribs present · R01, R03, R05, R06, R08, R10. Mass **161.705 g**. Cost index **197.981**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.50271011 | 0.04728989 | 95.21076 | 0 | — |
| B | Dominated | 0.50271011 | 0.14728989 | 95.21076 | 0 | — |
| C | Rejected | 0.57811662 | -0.02811662 | 109.49238 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 37. Layout 921 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `dcbbd4cd1644543dbe2e2827750aeee2e09ca4112cf22cd7274005b988c9ee05`
- C · `6bf617e40ffa3897cafbe296d9817c2ee8799374e0a3f42147b0cde8ef50b3c5`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 921 · G1](LAYOUT-921.md) · `LAYOUT-921`
