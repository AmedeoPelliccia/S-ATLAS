[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/x21/output/engineering/STD_STACK-I.json)

# Frequency response · STD · STACK-I

`AMPEL360/VIB-STD-STACK-I`

Adjusted peak 0.157451 m/s² at 45 Hz. Margin +0.092549 m/s².

0 exceedances across 31 frequencies at `FLOOR-P01-Z`. Accelerations and margins are in m/s².

| Hz | RMS | Adjusted | Margin | Result |
| --- | --- | --- | --- | --- |
| 45 | 0.143138 | 0.157451 | +0.092549 | PASS |
| 46 | 0.129103 | 0.142013 | +0.107987 | PASS |
| 47 | 0.114271 | 0.125698 | +0.124302 | PASS |
| 48 | 0.100493 | 0.110542 | +0.139458 | PASS |
| 49 | 0.088475 | 0.097322 | +0.152678 | PASS |
| 50 | 0.078282 | 0.086110 | +0.163890 | PASS |
| 51 | 0.069720 | 0.076692 | +0.173308 | PASS |
| 52 | 0.062531 | 0.068784 | +0.181216 | PASS |
| 53 | 0.056467 | 0.062114 | +0.187886 | PASS |
| 54 | 0.051320 | 0.056452 | +0.193548 | PASS |
| 55 | 0.046918 | 0.051610 | +0.198390 | PASS |
| 56 | 0.043125 | 0.047438 | +0.202562 | PASS |
| 57 | 0.039833 | 0.043817 | +0.206183 | PASS |
| 58 | 0.036956 | 0.040651 | +0.209349 | PASS |
| 59 | 0.034424 | 0.037867 | +0.212133 | PASS |
| 60 | 0.032184 | 0.035402 | +0.214598 | PASS |
| 61 | 0.030189 | 0.033208 | +0.216792 | PASS |
| 62 | 0.028405 | 0.031246 | +0.218754 | PASS |
| 63 | 0.026801 | 0.029481 | +0.220519 | PASS |
| 64 | 0.025352 | 0.027888 | +0.222112 | PASS |
| 65 | 0.024039 | 0.026443 | +0.223557 | PASS |
| 66 | 0.022844 | 0.025128 | +0.224872 | PASS |
| 67 | 0.021752 | 0.023927 | +0.226073 | PASS |
| 68 | 0.020751 | 0.022826 | +0.227174 | PASS |
| 69 | 0.019831 | 0.021814 | +0.228186 | PASS |
| 70 | 0.018983 | 0.020881 | +0.229119 | PASS |
| 71 | 0.018199 | 0.020019 | +0.229981 | PASS |
| 72 | 0.017472 | 0.019219 | +0.230781 | PASS |
| 73 | 0.016797 | 0.018477 | +0.231523 | PASS |
| 74 | 0.016169 | 0.017786 | +0.232214 | PASS |
| 75 | 0.015583 | 0.017141 | +0.232859 | PASS |

## Outgoing relationships

- This node → checks → [Floor vibration comfort requirement](REQ-COMF-21-50-001.md) · `REQ-COMF-21-50-001`
- This node → uses → [Dynamic model with two degrees of freedom](VIB-2DOF-21-50.md) · `VIB-2DOF-21-50`
- This node → simulates → [STD · Interface CAB-STD](OPT-STD.md) · `OPT-STD`

## Incoming relationships

- [STD · STACK-I · PASS](../event/X21-003.md) → records → This node · `X21-003`
