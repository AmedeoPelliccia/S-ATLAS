[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/x21/sources/stack_I.json)

# STACK-I · Staffa 682

`AMPEL360/STACK-I`

Massa della staffa 162.631 g · Supporto SUP-I.

| Ordine | Modifica | Da | A |
| --- | --- | --- | --- |
| 1 | MOD-2150-I1 | SIM-2150-BASE | SIM-2150-682 |
| 2 | MOD-2150-I2 | SUP-BASE | SUP-I |

Rigidezza del supporto 400000 N/m. Smorzamento 700 N·s/m.

## In uscita

- Qui → integra → [Staffa 682 · G1](../layout/LAYOUT-682.md) · `LAYOUT-682`
- Qui → include → [SUP-I · STD](SUP-I.md) · `SUP-I`
- Qui → modifica → [Configurazione iniziale del pack](PACK-REF-00.md) · `PACK-REF-00`

## In ingresso

- [Decisione di configurazione · STACK-I](SIM-CM-STD.md) → seleziona → Qui · `SIM-CM-STD`
- [STD · STACK-I · PASS](../event/X21-003.md) → valuta → Qui · `X21-003`
- [STD · Confronto delle alternative](../event/X21-004.md) → raccomanda → Qui · `X21-004`
- [CUSTOM · STACK-I · PASS](../event/X21-011.md) → valuta → Qui · `X21-011`
