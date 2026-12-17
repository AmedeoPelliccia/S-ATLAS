[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 954 · G1

`AMPEL360/LAYOUT-954`

A dominated · B dominated · C dominated

### G1 layout

`0101110111` from R01 to R10. Ribs present · R02, R04, R05, R06, R08, R09, R10. Mass **167.366 g**. Cost index **188.161**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.44225881 | 0.10774119 | 90.59373 | 0 | — |
| B | Dominated | 0.44225881 | 0.20774119 | 90.59373 | 0 | — |
| C | Dominated | 0.50859763 | 0.04140237 | 104.18279 | 0 | — |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 42. Layout 922 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `749ba5cd11c8e89fec7960fecccca13395c490b676f7a64f14cb592cd10e2d92`
- C · `f99c247d986387015d75fa28c01d2a093c12960d93e24c42cec3a6eebdccd604`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 922 · G1](LAYOUT-922.md) · `LAYOUT-922`

## Incoming relationships

- [Bracket 699 · G1](LAYOUT-699.md) → has as its last dominating layout → This node · `LAYOUT-699`
- [Bracket 939 · G1](LAYOUT-939.md) → has as its last dominating layout → This node · `LAYOUT-939`
