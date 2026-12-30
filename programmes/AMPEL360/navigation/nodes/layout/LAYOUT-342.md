[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/reports/assessments.csv)

# Bracket 342 · G1

`AMPEL360/LAYOUT-342`

A on the front · B on the front · C rejected

### G1 layout

`0110101010` from R01 to R10. Ribs present · R02, R03, R05, R07, R09. Mass **156.174 g**. Cost index **185.886**.

### Responses and assessments

| Case | Result | Tip deflection (mm) | Margin (mm) | Nominal stress (MPa) | Blocked openings | Violated constraints |
| --- | --- | --- | --- | --- | --- | --- |
| A | On the front | 0.54066439 | 0.00933561 | 103.11901 | 0 | — |
| B | On the front | 0.54066439 | 0.10933561 | 103.11901 | 0 | — |
| C | Rejected | 0.62176405 | -0.07176405 | 118.58686 | 0 | tip deflection |

The margin is the deflection limit minus the calculated tip deflection. B revises the limit used in A. C increases the loads in A by 15%. This synthetic static study confers no product approval.

### Proportional loading

**Pareto interval** · `[1, 1.0172669246553483]`. Number of layouts that dominate this candidate in A · 0. The interval applies to load factors λ from 1 to 1.15 under the constraints of A. Square brackets indicate inclusive bounds.

### SHA-256 hashes of the responses

- A and B · `8e925466222657bcbae2c57423188980162c3e2e672034fb9f120c51ad37496f`
- C · `a0dd9f182e39feade3c161065525e198e1bb640bb807e56cae7720fff467d364`

## Outgoing relationships

- This node → belongs to → [G1 · Cooling pack bracket](../family/FAMILY-G1.md) · `FAMILY-G1`

## Incoming relationships

- [Scenario A · Reference](../scenario/SCENARIO-A.md) → includes on the front → This node · `SCENARIO-A`
- [Scenario B · Higher deflection limit](../scenario/SCENARIO-B.md) → includes on the front → This node · `SCENARIO-B`
