[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/x21/output/engineering/CUSTOM_STACK-I.json)

# Frequency response · CUSTOM · STACK-I

`AMPEL360/VIB-CUSTOM-STACK-I`

Adjusted peak 0.046106 m/s² at 45 Hz. Margin +0.203894 m/s².

0 exceedances across 31 frequencies at `FLOOR-P01-Z`. Accelerations and margins are in m/s².

| Hz | RMS | Adjusted | Margin | Result |
| --- | --- | --- | --- | --- |
| 45 | 0.041914 | 0.046106 | +0.203894 | PASS |
| 46 | 0.040449 | 0.044493 | +0.205507 | PASS |
| 47 | 0.038958 | 0.042853 | +0.207147 | PASS |
| 48 | 0.037459 | 0.041204 | +0.208796 | PASS |
| 49 | 0.035968 | 0.039564 | +0.210436 | PASS |
| 50 | 0.034499 | 0.037949 | +0.212051 | PASS |
| 51 | 0.033065 | 0.036372 | +0.213628 | PASS |
| 52 | 0.031674 | 0.034842 | +0.215158 | PASS |
| 53 | 0.030334 | 0.033367 | +0.216633 | PASS |
| 54 | 0.029048 | 0.031953 | +0.218047 | PASS |
| 55 | 0.027821 | 0.030603 | +0.219397 | PASS |
| 56 | 0.026652 | 0.029318 | +0.220682 | PASS |
| 57 | 0.025543 | 0.028098 | +0.221902 | PASS |
| 58 | 0.024493 | 0.026942 | +0.223058 | PASS |
| 59 | 0.023499 | 0.025849 | +0.224151 | PASS |
| 60 | 0.022560 | 0.024816 | +0.225184 | PASS |
| 61 | 0.021674 | 0.023841 | +0.226159 | PASS |
| 62 | 0.020838 | 0.022921 | +0.227079 | PASS |
| 63 | 0.020049 | 0.022053 | +0.227947 | PASS |
| 64 | 0.019304 | 0.021235 | +0.228765 | PASS |
| 65 | 0.018602 | 0.020462 | +0.229538 | PASS |
| 66 | 0.017939 | 0.019733 | +0.230267 | PASS |
| 67 | 0.017313 | 0.019044 | +0.230956 | PASS |
| 68 | 0.016722 | 0.018394 | +0.231606 | PASS |
| 69 | 0.016163 | 0.017779 | +0.232221 | PASS |
| 70 | 0.015634 | 0.017198 | +0.232802 | PASS |
| 71 | 0.015134 | 0.016647 | +0.233353 | PASS |
| 72 | 0.014660 | 0.016126 | +0.233874 | PASS |
| 73 | 0.014210 | 0.015631 | +0.234369 | PASS |
| 74 | 0.013784 | 0.015162 | +0.234838 | PASS |
| 75 | 0.013379 | 0.014717 | +0.235283 | PASS |

## Outgoing relationships

- This node → checks → [Floor vibration comfort requirement](REQ-COMF-21-50-001.md) · `REQ-COMF-21-50-001`
- This node → uses → [Dynamic model with two degrees of freedom](VIB-2DOF-21-50.md) · `VIB-2DOF-21-50`
- This node → simulates → [CUSTOM · Interface CAB-ISO](OPT-CUSTOM.md) · `OPT-CUSTOM`

## Incoming relationships

- [CUSTOM · STACK-I · PASS](../event/X21-011.md) → records → This node · `X21-011`
