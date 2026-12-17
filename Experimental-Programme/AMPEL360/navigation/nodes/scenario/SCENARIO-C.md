[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/events/C.json)

# Scenario C · Carichi maggiorati del 15%

`AMPEL360/SCENARIO-C`

38 ammesse, 5 sul fronte. La più leggera è la 869.

### Condizioni

Si ricalcolano tutte le risposte. Le 19 geometrie del fronte di A sono ora escluse. Cinque alternative prima dominate entrano nel fronte.

Fattore λ **1,150**, freccia ≤ **0,550 mm**, tensione ≤ **140 MPa**, nessun varco ostruito. Su 1024 geometrie, 986 sono escluse e 33 sono dominate.

### Fronte in ordine di massa crescente

| Geometria | Massa (g) | Costo (indice) | Freccia (mm) | Tensione (MPa) |
| --- | --- | --- | --- | --- |
| 869 | 159,318 | 203,929 | 0,54939959 | 111,57308 |
| 921 | 160,974 | 194,506 | 0,52711806 | 104,10818 |
| 918 | 161,016 | 190,034 | 0,54277975 | 97,87913 |
| 937 | 162,674 | 177,611 | 0,54753129 | 101,72741 |
| 922 | 162,861 | 176,233 | 0,53408183 | 106,39651 |

Operazione `SOLVE` · Esito `PROPOSED`. La valutazione non ratifica una configurazione.

## In uscita

- Qui → varia → [Scenario A · Riferimento](SCENARIO-A.md) · `SCENARIO-A`
- Qui → include nel fronte → [Staffa 869 · G1](../layout/LAYOUT-869.md) · `LAYOUT-869`
- Qui → include nel fronte → [Staffa 921 · G1](../layout/LAYOUT-921.md) · `LAYOUT-921`
- Qui → include nel fronte → [Staffa 918 · G1](../layout/LAYOUT-918.md) · `LAYOUT-918`
- Qui → include nel fronte → [Staffa 937 · G1](../layout/LAYOUT-937.md) · `LAYOUT-937`
- Qui → include nel fronte → [Staffa 922 · G1](../layout/LAYOUT-922.md) · `LAYOUT-922`

## In ingresso

- [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) → valuta → Qui · `FAMILY-G1`
