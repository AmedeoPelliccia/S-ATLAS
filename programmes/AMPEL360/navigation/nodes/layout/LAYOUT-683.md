[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 683 · G1

`AMPEL360/LAYOUT-683`

A dominated · B dominated · C rejected

### G1 layout

`1101010101` from R01 to R10. Ribs present · R01, R02, R04, R06, R08, R10. Mass **166.325 g**. Cost index **172.485**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominated | 0.51367485 | 0.03632515 | 80.19612 | 0 | — |
| B | Dominated | 0.51367485 | 0.13632515 | 80.19612 | 0 | — |
| C | Rejected | 0.59072608 | -0.04072608 | 92.22553 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · No interval. Number of layouts that dominate this candidate in A · 17. Layout 874 dominates this candidate wherever the candidate is feasible in the study range. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `769a3e7a3e69999ff6a504cbbc74dea76c4c0ef9416be750a8a665a85eacb6e2`
- C · `58f8113e8f94470eac16ca8aa783e696717b1fcfa3ed07ed4b5940050898d671`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`
- This node → has as its last dominating layout → [Bracket 874 · G1](LAYOUT-874.md) · `LAYOUT-874`
