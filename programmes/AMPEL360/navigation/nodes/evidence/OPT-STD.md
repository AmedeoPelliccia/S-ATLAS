[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/x21/sources/cabin_STD.json)

# STD · Interface CAB-STD

`AMPEL360/OPT-STD`

CR-001 · Select the lightest bracket among the feasible alternatives.

Floor modal mass 60 kg. Stiffness 4e+06 N/m. Damping 2200 N·s/m.

## Outgoing relationships

- This node → inherits → [Static check inherited from G1](STATIC-G1-A.md) · `STATIC-G1-A`

## Incoming relationships

- [STD · Change request CR-001](../event/X21-001.md) → configures → This node · `X21-001`
- [Frequency response · STD · STACK-L](VIB-STD-STACK-L.md) → simulates → This node · `VIB-STD-STACK-L`
- [Frequency response · STD · STACK-I](VIB-STD-STACK-I.md) → simulates → This node · `VIB-STD-STACK-I`
