[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 359 · G1

`AMPEL360/LAYOUT-359`

A dominated · B dominated · C rejected

### G1 layout

`1110011010` from R01 to R10. Ribs present · R01, R02, R03, R06, R07, R09. Mass **161.567 g**. Cost index **209.392**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.49623956 | 0.05376044 | 104.06331 | 0 | — |
| B | Dominated | 0.49623956 | 0.15376044 | 104.06331 | 0 | — |
| C | Rejected | 0.57067549 | -0.02067549 | 119.67280 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 43. Layout 921 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `9cf7e8c73d032a6e3a62ca53215c5319f7fde15514390366017710b96fa0ce08`
- C · `9d4e51b9cd6ae7a4baa44b896bef057beda55eab71f4f7467cb11e63d9945552`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 921 · G1](LAYOUT-921.md) · `LAYOUT-921`
