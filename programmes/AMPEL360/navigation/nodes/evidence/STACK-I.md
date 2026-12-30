[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/x21/sources/stack_I.json)

# STACK-I · Bracket 682

`AMPEL360/STACK-I`

Bracket mass 162.631 g · Support SUP-I.

| Order | Change | From | To |
| --- | --- | --- | --- |
| 1 | MOD-2150-I1 | SIM-2150-BASE | SIM-2150-682 |
| 2 | MOD-2150-I2 | SUP-BASE | SUP-I |

Support stiffness 400000 N/m. Damping 700 N·s/m.

## Outgoing relationships

- This node → incorporates → [Bracket 682 · G1](../layout/LAYOUT-682.md) · `LAYOUT-682`
- This node → includes → [SUP-I · STD](SUP-I.md) · `SUP-I`
- This node → changes → [Initial cooling pack configuration](PACK-REF-00.md) · `PACK-REF-00`

## Incoming relationships

- [Configuration decision · STACK-I](SIM-CM-STD.md) → selects → This node · `SIM-CM-STD`
- [STD · STACK-I · PASS](../event/X21-003.md) → assesses → This node · `X21-003`
- [STD · Comparison of alternatives](../event/X21-004.md) → recommends → This node · `X21-004`
- [CUSTOM · STACK-I · PASS](../event/X21-011.md) → assesses → This node · `X21-011`
