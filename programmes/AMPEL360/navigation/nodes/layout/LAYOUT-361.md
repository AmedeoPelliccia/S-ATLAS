[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 361 · G1

`AMPEL360/LAYOUT-361`

A on the front · B on the front · C rejected

### G1 layout

`1001011010` from R01 to R10. Ribs present · R01, R04, R06, R07, R09. Mass **157.831 g**. Cost index **178.463**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | On the front | 0.51684384 | 0.03315616 | 103.53457 | 0 | — |
| B | On the front | 0.51684384 | 0.13315616 | 103.53457 | 0 | — |
| C | Rejected | 0.59437042 | -0.04437042 | 119.06475 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `[1, 1.064151214800569]`. Number of layouts that dominate this candidate in A · 0. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `37fb6e688947d161c24807e997653115eec2d122ab9743b3da61f199b36914c4`
- C · `425eab8d0d022282f3aa721408cc73615e70a70d6666193ad5a1e46f3c4dfb02`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`

## Incoming relationships

- [Scenario A · Reference](../scenario/SCENARIO-A.md) → includes on the front → This node · `SCENARIO-A`
- [Scenario B · Higher deflection limit](../scenario/SCENARIO-B.md) → includes on the front → This node · `SCENARIO-B`
- [Bracket 358 · G1](LAYOUT-358.md) → has as its last dominating layout → This node · `LAYOUT-358`
