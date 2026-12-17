[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/x21/sources/stack_L.json)

# STACK-L · Staffa 597

`AMPEL360/STACK-L`

Massa della staffa 155.689 g · Supporto SUP-L.

| Ordine | Modifica | Da | A |
| --- | --- | --- | --- |
| 1 | MOD-2150-L1 | SIM-2150-BASE | SIM-2150-597 |
| 2 | MOD-2150-L2 | SUP-BASE | SUP-L |

Rigidezza del supporto 1.4e+06 N/m. Smorzamento 850 N·s/m.

## In uscita

- Qui → integra → [Staffa 597 · G1](../layout/LAYOUT-597.md) · `LAYOUT-597`
- Qui → include → [SUP-L · CUSTOM](SUP-L.md) · `SUP-L`
- Qui → modifica → [Configurazione iniziale del pack](PACK-REF-00.md) · `PACK-REF-00`

## In ingresso

- [Decisione di configurazione · STACK-L](SIM-CM-CUSTOM.md) → seleziona → Qui · `SIM-CM-CUSTOM`
- [Decisione di configurazione · STACK-I](SIM-CM-STD.md) → respinge → Qui · `SIM-CM-STD`
- [STD · STACK-L · FAIL](../event/X21-002.md) → valuta → Qui · `X21-002`
- [CUSTOM · Riattivazione di STACK-L](../event/X21-009.md) → recupera → Qui · `X21-009`
- [CUSTOM · STACK-L · PASS](../event/X21-010.md) → valuta → Qui · `X21-010`
- [CUSTOM · Confronto delle alternative](../event/X21-012.md) → raccomanda → Qui · `X21-012`
