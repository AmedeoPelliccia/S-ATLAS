[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/events/C.json)

# Scenario C · 15% higher loads

`AMPEL360/SCENARIO-C`

38 feasible layouts, 5 on the front. Layout 869 is the lightest.

### Conditions

C recalculates all responses. All 19 layouts on the original Pareto front now fail. Five previously dominated alternatives form the new front.

Load factor λ **1.150**, tip deflection ≤ **0.550 mm**, nominal stress ≤ **140 MPa**, no blocked openings. Of the 1,024 layouts assessed, 986 fail the constraints and 33 are dominated.

### Pareto front in ascending order of mass

| Layout | Mass (g) | Cost index | Tip deflection (mm) | Nominal stress (MPa) |
| --- | --- | --- | --- | --- |
| 869 | 159.318 | 203.929 | 0.54939959 | 111.57308 |
| 921 | 160.974 | 194.506 | 0.52711806 | 104.10818 |
| 918 | 161.016 | 190.034 | 0.54277975 | 97.87913 |
| 937 | 162.674 | 177.611 | 0.54753129 | 101.72741 |
| 922 | 162.861 | 176.233 | 0.53408183 | 106.39651 |

Operation `SOLVE` · Result `PROPOSED`. The assessment grants no configuration approval.

## Outgoing relationships

- This node → varies from → [Scenario A · Reference](SCENARIO-A.md) · `SCENARIO-A`
- This node → includes on the front → [Bracket 869 · G1](../layout/LAYOUT-869.md) · `LAYOUT-869`
- This node → includes on the front → [Bracket 921 · G1](../layout/LAYOUT-921.md) · `LAYOUT-921`
- This node → includes on the front → [Bracket 918 · G1](../layout/LAYOUT-918.md) · `LAYOUT-918`
- This node → includes on the front → [Bracket 937 · G1](../layout/LAYOUT-937.md) · `LAYOUT-937`
- This node → includes on the front → [Bracket 922 · G1](../layout/LAYOUT-922.md) · `LAYOUT-922`

## Incoming relationships

- [G1 · Cooling pack bracket](../family/FAMILY-G1.md) → assesses → This node · `FAMILY-G1`
