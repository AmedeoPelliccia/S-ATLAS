[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 870 · G1

`AMPEL360/LAYOUT-870`

A dominated · B dominated · C dominated

### G1 layout

`0110011011` from R01 to R10. Ribs present · R02, R03, R06, R07, R09, R10. Mass **161.204 g**. Cost index **190.656**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.46331145 | 0.08668855 | 87.22767 | 0 | — |
| B | Dominated | 0.46331145 | 0.18668855 | 87.22767 | 0 | — |
| C | Dominated | 0.53280816 | 0.01719184 | 100.31182 | 0 | — |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 28. Layout 918 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `08282ca743f08e99632c9b09af7dbcc3d0c68eab8233caaa74665c1c85929247`
- C · `8a06660dd92a2d41ba5ce2fbcf781945c64a7e05dca3e865470c0752d2669c84`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 918 · G1](LAYOUT-918.md) · `LAYOUT-918`

## Incoming relationships

- [Bracket 363 · G1](LAYOUT-363.md) → has as its last dominating layout → This node · `LAYOUT-363`
