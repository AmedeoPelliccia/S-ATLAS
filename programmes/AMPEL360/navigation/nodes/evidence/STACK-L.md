[AMPEL360 · Experimental Programme](../../README.md) · [Source](../../../demonstrators/x21/sources/stack_L.json)

# STACK-L · Bracket 597

`AMPEL360/STACK-L`

Bracket mass 155.689 g · Support SUP-L.

| Order | Change | From | To |
| --- | --- | --- | --- |
| 1 | MOD-2150-L1 | SIM-2150-BASE | SIM-2150-597 |
| 2 | MOD-2150-L2 | SUP-BASE | SUP-L |

Support stiffness 1.4e+06 N/m. Damping 850 N·s/m.

## Outgoing relationships

- This node → incorporates → [Bracket 597 · G1](../layout/LAYOUT-597.md) · `LAYOUT-597`
- This node → includes → [SUP-L · CUSTOM](SUP-L.md) · `SUP-L`
- This node → changes → [Initial cooling pack configuration](PACK-REF-00.md) · `PACK-REF-00`

## Incoming relationships

- [Configuration decision · STACK-L](SIM-CM-CUSTOM.md) → selects → This node · `SIM-CM-CUSTOM`
- [Configuration decision · STACK-I](SIM-CM-STD.md) → rejects → This node · `SIM-CM-STD`
- [STD · STACK-L · FAIL](../event/X21-002.md) → assesses → This node · `X21-002`
- [CUSTOM · Reactivation of STACK-L](../event/X21-009.md) → retrieves → This node · `X21-009`
- [CUSTOM · STACK-L · PASS](../event/X21-010.md) → assesses → This node · `X21-010`
- [CUSTOM · Comparison of alternatives](../event/X21-012.md) → recommends → This node · `X21-012`
