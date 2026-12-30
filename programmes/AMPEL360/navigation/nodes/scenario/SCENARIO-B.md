[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/cldb/events/B.json)

# Scenario B · Higher deflection limit

`AMPEL360/SCENARIO-B`

108 feasible layouts, 20 on the front. Layout 341 is the lightest.

### Conditions

B reuses the physical responses from A. The revised limit makes layout 341 feasible.

Load factor λ **1.000**, tip deflection ≤ **0.650 mm**, nominal stress ≤ **140 MPa**, no blocked openings. Of the 1,024 layouts assessed, 916 fail the constraints and 88 are dominated.

### Pareto front in ascending order of mass

| Layout | Mass (g) | Cost index | Tip deflection (mm) | Nominal stress (MPa) |
| --- | --- | --- | --- | --- |
| 341 | 154.287 | 199.160 | 0.55578939 | 103.04595 |
| 597 | 155.689 | 193.571 | 0.54874236 | 95.40347 |
| 357 | 155.986 | 192.264 | 0.52047851 | 104.02205 |
| 345 | 156.132 | 190.359 | 0.52643084 | 102.79283 |
| 342 | 156.174 | 185.886 | 0.54066439 | 103.11901 |
| 661 | 157.200 | 183.553 | 0.53705059 | 95.03737 |
| 421 | 157.498 | 182.246 | 0.50857848 | 99.15670 |
| 598 | 157.576 | 180.297 | 0.53366093 | 92.41975 |
| 361 | 157.831 | 178.463 | 0.51684384 | 103.53457 |
| 346 | 158.019 | 172.085 | 0.53269098 | 102.88334 |
| 677 | 158.899 | 171.658 | 0.53030439 | 97.01115 |
| 662 | 159.087 | 170.280 | 0.52181949 | 85.13941 |
| 425 | 159.342 | 168.446 | 0.50493260 | 98.70454 |
| 602 | 159.421 | 166.496 | 0.52558826 | 92.80374 |
| 362 | 159.718 | 160.190 | 0.52336530 | 103.61252 |
| 681 | 160.744 | 157.857 | 0.52665913 | 88.46503 |
| 666 | 160.932 | 156.479 | 0.51429684 | 92.51278 |
| 618 | 161.120 | 154.601 | 0.51682618 | 90.25514 |
| 426 | 161.229 | 150.172 | 0.51140607 | 98.76190 |
| 682 | 162.631 | 139.583 | 0.53321912 | 90.50462 |

Operation `REUSE` · Result `PROPOSED`. The assessment grants no configuration approval.

## Outgoing relationships

- This node → varies from → [Scenario A · Reference](SCENARIO-A.md) · `SCENARIO-A`
- This node → includes on the front → [Bracket 341 · G1](../layout/LAYOUT-341.md) · `LAYOUT-341`
- This node → includes on the front → [Bracket 597 · G1](../layout/LAYOUT-597.md) · `LAYOUT-597`
- This node → includes on the front → [Bracket 357 · G1](../layout/LAYOUT-357.md) · `LAYOUT-357`
- This node → includes on the front → [Bracket 345 · G1](../layout/LAYOUT-345.md) · `LAYOUT-345`
- This node → includes on the front → [Bracket 342 · G1](../layout/LAYOUT-342.md) · `LAYOUT-342`
- This node → includes on the front → [Bracket 661 · G1](../layout/LAYOUT-661.md) · `LAYOUT-661`
- This node → includes on the front → [Bracket 421 · G1](../layout/LAYOUT-421.md) · `LAYOUT-421`
- This node → includes on the front → [Bracket 598 · G1](../layout/LAYOUT-598.md) · `LAYOUT-598`
- This node → includes on the front → [Bracket 361 · G1](../layout/LAYOUT-361.md) · `LAYOUT-361`
- This node → includes on the front → [Bracket 346 · G1](../layout/LAYOUT-346.md) · `LAYOUT-346`
- This node → includes on the front → [Bracket 677 · G1](../layout/LAYOUT-677.md) · `LAYOUT-677`
- This node → includes on the front → [Bracket 662 · G1](../layout/LAYOUT-662.md) · `LAYOUT-662`
- This node → includes on the front → [Bracket 425 · G1](../layout/LAYOUT-425.md) · `LAYOUT-425`
- This node → includes on the front → [Bracket 602 · G1](../layout/LAYOUT-602.md) · `LAYOUT-602`
- This node → includes on the front → [Bracket 362 · G1](../layout/LAYOUT-362.md) · `LAYOUT-362`
- This node → includes on the front → [Bracket 681 · G1](../layout/LAYOUT-681.md) · `LAYOUT-681`
- This node → includes on the front → [Bracket 666 · G1](../layout/LAYOUT-666.md) · `LAYOUT-666`
- This node → includes on the front → [Bracket 618 · G1](../layout/LAYOUT-618.md) · `LAYOUT-618`
- This node → includes on the front → [Bracket 426 · G1](../layout/LAYOUT-426.md) · `LAYOUT-426`
- This node → includes on the front → [Bracket 682 · G1](../layout/LAYOUT-682.md) · `LAYOUT-682`

## Incoming relationships

- [G1 · Cooling pack bracket](../family/FAMILY-G1.md) → assesses → This node · `FAMILY-G1`
- [341 · Revisiting a decision when the limit changes](../review/REVIEW-341.md) → reconstructs → This node · `REVIEW-341`
