[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 425 · G1

`AMPEL360/LAYOUT-425`

A on the front · B on the front · C rejected

### G1 layout

`1001010110` from R01 to R10. Ribs present · R01, R04, R06, R08, R09. Mass **159.342 g**. Cost index **168.446**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | On the front | 0.50493260 | 0.04506740 | 98.70454 | 0 | — |
| B | On the front | 0.50493260 | 0.14506740 | 98.70454 | 0 | — |
| C | Rejected | 0.58067248 | -0.03067248 | 113.51023 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `[1, 1.0892542986566243]`. Number of layouts that dominate this candidate in A · 0. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `87ef2e30e3eb9d8f6867c4ef7c43d278d2c2b9be5cdb249818fc0ab9d358b152`
- C · `45aaa2ad9fbdbe99f91a0540cde11fd9593f2ff098590d3b26a0dd37a9b122ef`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`

## Incoming relationships

- [Scenario A · Reference](../scenario/SCENARIO-A.md) → includes on the front → This node · `SCENARIO-A`
- [Scenario B · Higher deflection limit](../scenario/SCENARIO-B.md) → includes on the front → This node · `SCENARIO-B`
- [Bracket 422 · G1](LAYOUT-422.md) → has as its last dominating layout → This node · `LAYOUT-422`
