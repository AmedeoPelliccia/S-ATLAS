[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/x21/sources/static.json)

# Verifica statica ereditata da G1

`AMPEL360/STATIC-G1-A`

Il filtro statico precede il confronto dinamico.

| Layout | Bit | Scenario | Esito |
| --- | --- | --- | --- |
| 597 | 1010101001 | A | pareto |
| 682 | 0101010101 | A | pareto |

## In uscita

- Qui → valuta → [Staffa 597 · G1](../layout/LAYOUT-597.md) · `LAYOUT-597`
- Qui → valuta → [Staffa 682 · G1](../layout/LAYOUT-682.md) · `LAYOUT-682`

## In ingresso

- [CUSTOM · Interfaccia CAB-ISO](OPT-CUSTOM.md) → eredita → Qui · `OPT-CUSTOM`
- [STD · Interfaccia CAB-STD](OPT-STD.md) → eredita → Qui · `OPT-STD`
- [CLDB](../../../../../System-of-Systems/navigation/nodes/core/CLDB.md) → conserva → Qui · `CLDB`
