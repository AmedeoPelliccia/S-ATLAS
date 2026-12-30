[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/x21/output/engineering/CUSTOM_STACK-L.json)

# Frequency response · CUSTOM · STACK-L

`AMPEL360/VIB-CUSTOM-STACK-L`

Adjusted peak 0.201951 m/s² at 45 Hz. Margin +0.048049 m/s².

0 exceedances across 31 frequencies at `FLOOR-P01-Z`. Accelerations and margins are in m/s².

| Hz | RMS | Adjusted | Margin | Result |
| --- | --- | --- | --- | --- |
| 45 | 0.183592 | 0.201951 | +0.048049 | PASS |
| 46 | 0.182556 | 0.200812 | +0.049188 | PASS |
| 47 | 0.181335 | 0.199469 | +0.050531 | PASS |
| 48 | 0.179783 | 0.197761 | +0.052239 | PASS |
| 49 | 0.177762 | 0.195538 | +0.054462 | PASS |
| 50 | 0.175155 | 0.192671 | +0.057329 | PASS |
| 51 | 0.171881 | 0.189069 | +0.060931 | PASS |
| 52 | 0.167899 | 0.184689 | +0.065311 | PASS |
| 53 | 0.163222 | 0.179544 | +0.070456 | PASS |
| 54 | 0.157909 | 0.173700 | +0.076300 | PASS |
| 55 | 0.152063 | 0.167269 | +0.082731 | PASS |
| 56 | 0.145813 | 0.160394 | +0.089606 | PASS |
| 57 | 0.139299 | 0.153229 | +0.096771 | PASS |
| 58 | 0.132662 | 0.145929 | +0.104071 | PASS |
| 59 | 0.126028 | 0.138631 | +0.111369 | PASS |
| 60 | 0.119502 | 0.131452 | +0.118548 | PASS |
| 61 | 0.113167 | 0.124483 | +0.125517 | PASS |
| 62 | 0.107083 | 0.117791 | +0.132209 | PASS |
| 63 | 0.101290 | 0.111419 | +0.138581 | PASS |
| 64 | 0.095811 | 0.105392 | +0.144608 | PASS |
| 65 | 0.090656 | 0.099721 | +0.150279 | PASS |
| 66 | 0.085823 | 0.094406 | +0.155594 | PASS |
| 67 | 0.081307 | 0.089437 | +0.160563 | PASS |
| 68 | 0.077093 | 0.084802 | +0.165198 | PASS |
| 69 | 0.073167 | 0.080483 | +0.169517 | PASS |
| 70 | 0.069511 | 0.076462 | +0.173538 | PASS |
| 71 | 0.066107 | 0.072718 | +0.177282 | PASS |
| 72 | 0.062938 | 0.069232 | +0.180768 | PASS |
| 73 | 0.059987 | 0.065985 | +0.184015 | PASS |
| 74 | 0.057236 | 0.062960 | +0.187040 | PASS |
| 75 | 0.054670 | 0.060137 | +0.189863 | PASS |

## Outgoing relationships

- This node → checks → [Floor vibration comfort requirement](REQ-COMF-21-50-001.md) · `REQ-COMF-21-50-001`
- This node → uses → [Dynamic model with two degrees of freedom](VIB-2DOF-21-50.md) · `VIB-2DOF-21-50`
- This node → simulates → [CUSTOM · Interface CAB-ISO](OPT-CUSTOM.md) · `OPT-CUSTOM`

## Incoming relationships

- [CUSTOM · STACK-L · PASS](../event/X21-010.md) → records → This node · `X21-010`
