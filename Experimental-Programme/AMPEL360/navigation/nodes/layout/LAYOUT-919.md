[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 919 · G1

`AMPEL360/LAYOUT-919`

A dominated · B dominated · C dominated

### G1 layout

`1110100111` from R01 to R10. Ribs present · R01, R02, R03, R05, R08, R09, R10. Mass **164.710 g**. Cost index **220.435**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.46229749 | 0.08770251 | 76.14263 | 0 | — |
| B | Dominated | 0.46229749 | 0.18770251 | 76.14263 | 0 | — |
| C | Dominated | 0.53164212 | 0.01835788 | 87.56402 | 0 | — |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 78. Layout 886 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `8f34ee738403f15372ae5193ccb383372e1726e37019266807829f8a87edc81c`
- C · `d6ef4ff7074404857300961982ffcda30e4be4fd4ce8e382bf5108369c1c7006`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 886 · G1](LAYOUT-886.md) · `LAYOUT-886`
