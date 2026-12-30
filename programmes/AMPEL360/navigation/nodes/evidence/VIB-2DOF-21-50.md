[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/x21/sources/dynamics.json)

# Dynamic model with two degrees of freedom

`AMPEL360/VIB-2DOF-21-50`

Pack mass 20 kg · Sensor FLOOR-P01-Z.

The simulation combines support and floor parameters to calculate the steady-state response at each frequency.

## Outgoing relationships

- This node → models → [Integrated ECS](../sns/SNS-21-90.md) · `SNS-21-90`

## Incoming relationships

- [Frequency response · STD · STACK-L](VIB-STD-STACK-L.md) → uses → This node · `VIB-STD-STACK-L`
- [Frequency response · STD · STACK-I](VIB-STD-STACK-I.md) → uses → This node · `VIB-STD-STACK-I`
- [Frequency response · CUSTOM · STACK-L](VIB-CUSTOM-STACK-L.md) → uses → This node · `VIB-CUSTOM-STACK-L`
- [Frequency response · CUSTOM · STACK-I](VIB-CUSTOM-STACK-I.md) → uses → This node · `VIB-CUSTOM-STACK-I`
- [Vibration check](../doc/COMFORT.md) → describes → This node · `COMFORT`
