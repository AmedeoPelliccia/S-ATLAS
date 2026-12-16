[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/events/A.json)

# Scenario A · Riferimento

`AMPEL360/SCENARIO-A`

107 ammesse, 19 sul fronte. La più leggera è la 597.

### Condizioni

Il primo calcolo stabilisce il riferimento per due variazioni indipendenti.

Fattore λ **1,000**, freccia ≤ **0,550 mm**, tensione ≤ **140 MPa**, nessun varco ostruito. Su 1024 geometrie, 917 sono escluse e 88 sono dominate.

### Fronte in ordine di massa crescente

| Geometria | Massa (g) | Costo (indice) | Freccia (mm) | Tensione (MPa) |
| --- | --- | --- | --- | --- |
| 597 | 155,689 | 193,571 | 0,54874236 | 95,40347 |
| 357 | 155,986 | 192,264 | 0,52047851 | 104,02205 |
| 345 | 156,132 | 190,359 | 0,52643084 | 102,79283 |
| 342 | 156,174 | 185,886 | 0,54066439 | 103,11901 |
| 661 | 157,200 | 183,553 | 0,53705059 | 95,03737 |
| 421 | 157,498 | 182,246 | 0,50857848 | 99,15670 |
| 598 | 157,576 | 180,297 | 0,53366093 | 92,41975 |
| 361 | 157,831 | 178,463 | 0,51684384 | 103,53457 |
| 346 | 158,019 | 172,085 | 0,53269098 | 102,88334 |
| 677 | 158,899 | 171,658 | 0,53030439 | 97,01115 |
| 662 | 159,087 | 170,280 | 0,52181949 | 85,13941 |
| 425 | 159,342 | 168,446 | 0,50493260 | 98,70454 |
| 602 | 159,421 | 166,496 | 0,52558826 | 92,80374 |
| 362 | 159,718 | 160,190 | 0,52336530 | 103,61252 |
| 681 | 160,744 | 157,857 | 0,52665913 | 88,46503 |
| 666 | 160,932 | 156,479 | 0,51429684 | 92,51278 |
| 618 | 161,120 | 154,601 | 0,51682618 | 90,25514 |
| 426 | 161,229 | 150,172 | 0,51140607 | 98,76190 |
| 682 | 162,631 | 139,583 | 0,53321912 | 90,50462 |

Operazione `SOLVE` · Esito `REFERENCE`. La valutazione non ratifica una configurazione.

## In uscita

- Qui → include nel fronte → [Staffa 597 · G1](../layout/LAYOUT-597.md) · `LAYOUT-597`
- Qui → include nel fronte → [Staffa 357 · G1](../layout/LAYOUT-357.md) · `LAYOUT-357`
- Qui → include nel fronte → [Staffa 345 · G1](../layout/LAYOUT-345.md) · `LAYOUT-345`
- Qui → include nel fronte → [Staffa 342 · G1](../layout/LAYOUT-342.md) · `LAYOUT-342`
- Qui → include nel fronte → [Staffa 661 · G1](../layout/LAYOUT-661.md) · `LAYOUT-661`
- Qui → include nel fronte → [Staffa 421 · G1](../layout/LAYOUT-421.md) · `LAYOUT-421`
- Qui → include nel fronte → [Staffa 598 · G1](../layout/LAYOUT-598.md) · `LAYOUT-598`
- Qui → include nel fronte → [Staffa 361 · G1](../layout/LAYOUT-361.md) · `LAYOUT-361`
- Qui → include nel fronte → [Staffa 346 · G1](../layout/LAYOUT-346.md) · `LAYOUT-346`
- Qui → include nel fronte → [Staffa 677 · G1](../layout/LAYOUT-677.md) · `LAYOUT-677`
- Qui → include nel fronte → [Staffa 662 · G1](../layout/LAYOUT-662.md) · `LAYOUT-662`
- Qui → include nel fronte → [Staffa 425 · G1](../layout/LAYOUT-425.md) · `LAYOUT-425`
- Qui → include nel fronte → [Staffa 602 · G1](../layout/LAYOUT-602.md) · `LAYOUT-602`
- Qui → include nel fronte → [Staffa 362 · G1](../layout/LAYOUT-362.md) · `LAYOUT-362`
- Qui → include nel fronte → [Staffa 681 · G1](../layout/LAYOUT-681.md) · `LAYOUT-681`
- Qui → include nel fronte → [Staffa 666 · G1](../layout/LAYOUT-666.md) · `LAYOUT-666`
- Qui → include nel fronte → [Staffa 618 · G1](../layout/LAYOUT-618.md) · `LAYOUT-618`
- Qui → include nel fronte → [Staffa 426 · G1](../layout/LAYOUT-426.md) · `LAYOUT-426`
- Qui → include nel fronte → [Staffa 682 · G1](../layout/LAYOUT-682.md) · `LAYOUT-682`

## In ingresso

- [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) → valuta → Qui · `FAMILY-G1`
- [Scenario B · Soglia di freccia più alta](SCENARIO-B.md) → varia → Qui · `SCENARIO-B`
- [Scenario C · Carichi maggiorati del 15%](SCENARIO-C.md) → varia → Qui · `SCENARIO-C`
