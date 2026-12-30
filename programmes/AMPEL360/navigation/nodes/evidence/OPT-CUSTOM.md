[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/x21/sources/cabin_CUSTOM.json)

# CUSTOM · Interface CAB-ISO

`AMPEL360/OPT-CUSTOM`

CR-002 · Select the lightest bracket among the feasible alternatives.

Floor modal mass 60 kg. Stiffness 4e+06 N/m. Damping 11000 N·s/m.

## Outgoing relationships

- This node → inherits → [Static check inherited from G1](STATIC-G1-A.md) · `STATIC-G1-A`

## Incoming relationships

- [CUSTOM · Change request CR-002](../event/X21-008.md) → configures → This node · `X21-008`
- [Frequency response · CUSTOM · STACK-L](VIB-CUSTOM-STACK-L.md) → simulates → This node · `VIB-CUSTOM-STACK-L`
- [Frequency response · CUSTOM · STACK-I](VIB-CUSTOM-STACK-I.md) → simulates → This node · `VIB-CUSTOM-STACK-I`
