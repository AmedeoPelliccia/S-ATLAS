[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/x21/output/engineering/STD_STACK-L.json)

# Frequency response · STD · STACK-L

`AMPEL360/VIB-STD-STACK-L`

Adjusted peak 0.388123 m/s² at 54 Hz. Margin -0.138123 m/s².

16 exceedances across 31 frequencies at `FLOOR-P01-Z`. Accelerations and margins are in m/s².

| Hz | RMS | Adjusted | Margin | Result |
| --- | --- | --- | --- | --- |
| 45 | 0.241921 | 0.266113 | -0.016113 | FAIL |
| 46 | 0.249406 | 0.274346 | -0.024346 | FAIL |
| 47 | 0.259047 | 0.284952 | -0.034952 | FAIL |
| 48 | 0.270855 | 0.297941 | -0.047941 | FAIL |
| 49 | 0.284743 | 0.313217 | -0.063217 | FAIL |
| 50 | 0.300384 | 0.330423 | -0.080423 | FAIL |
| 51 | 0.316992 | 0.348691 | -0.098691 | FAIL |
| 52 | 0.333035 | 0.366339 | -0.116339 | FAIL |
| 53 | 0.346043 | 0.380648 | -0.130648 | FAIL |
| 54 | 0.352839 | 0.388123 | -0.138123 | FAIL |
| 55 | 0.350578 | 0.385635 | -0.135635 | FAIL |
| 56 | 0.338275 | 0.372103 | -0.122103 | FAIL |
| 57 | 0.317564 | 0.349321 | -0.099321 | FAIL |
| 58 | 0.291814 | 0.320995 | -0.070995 | FAIL |
| 59 | 0.264478 | 0.290926 | -0.040926 | FAIL |
| 60 | 0.238029 | 0.261831 | -0.011831 | FAIL |
| 61 | 0.213788 | 0.235167 | +0.014833 | PASS |
| 62 | 0.192241 | 0.211465 | +0.038535 | PASS |
| 63 | 0.173389 | 0.190728 | +0.059272 | PASS |
| 64 | 0.157009 | 0.172710 | +0.077290 | PASS |
| 65 | 0.142801 | 0.157081 | +0.092919 | PASS |
| 66 | 0.130458 | 0.143504 | +0.106496 | PASS |
| 67 | 0.119700 | 0.131670 | +0.118330 | PASS |
| 68 | 0.110284 | 0.121312 | +0.128688 | PASS |
| 69 | 0.102004 | 0.112204 | +0.137796 | PASS |
| 70 | 0.094688 | 0.104157 | +0.145843 | PASS |
| 71 | 0.088194 | 0.097014 | +0.152986 | PASS |
| 72 | 0.082402 | 0.090642 | +0.159358 | PASS |
| 73 | 0.077214 | 0.084935 | +0.165065 | PASS |
| 74 | 0.072546 | 0.079801 | +0.170199 | PASS |
| 75 | 0.068330 | 0.075164 | +0.174836 | PASS |

## Outgoing relationships

- This node → checks → [Floor vibration comfort requirement](REQ-COMF-21-50-001.md) · `REQ-COMF-21-50-001`
- This node → uses → [Dynamic model with two degrees of freedom](VIB-2DOF-21-50.md) · `VIB-2DOF-21-50`
- This node → simulates → [STD · Interface CAB-STD](OPT-STD.md) · `OPT-STD`

## Incoming relationships

- [STD · STACK-L · FAIL](../event/X21-002.md) → records → This node · `X21-002`
