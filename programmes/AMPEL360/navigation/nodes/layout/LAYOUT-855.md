[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 855 · G1

`AMPEL360/LAYOUT-855`

A dominated · B dominated · C rejected

### G1 layout

`1110101011` from R01 to R10. Ribs present · R01, R02, R03, R05, R07, R09, R10. Mass **163.199 g**. Cost index **227.953**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.48764185 | 0.06235815 | 87.47805 | 0 | — |
| B | Dominated | 0.48764185 | 0.16235815 | 87.47805 | 0 | — |
| C | Rejected | 0.56078813 | -0.01078813 | 100.59975 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 67. Layout 921 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `315a08f53267a85aa64a44907d53bf7e37b990bc9bbd5064519f1a8de5be0bdd`
- C · `a68c26b8c562c47cb0f6dd42511c2fdfa36476b18c20607d73aaed0545e33c50`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 921 · G1](LAYOUT-921.md) · `LAYOUT-921`
