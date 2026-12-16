[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 597 · G1

`AMPEL360/LAYOUT-597`

A sul fronte · B sul fronte · C esclusa

### Geometria G1

`1010101001` da R01 a R10. Nervature presenti: R01, R03, R05, R07, R10. Massa **155,689 g**. Indice di costo **193,571**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Sul fronte | 0,54874236 | 0,00125764 | 95,40347 | 0 | — |
| B | Sul fronte | 0,54874236 | 0,10125764 | 95,40347 | 0 | — |
| C | Esclusa | 0,63105371 | -0,08105371 | 109,71399 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `[1 ; 1,0022918594695118]`. Dominatori in A: 0. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `45359da55a03c28422b8b9685fe5eefafeae3e6d8834525ddf3009c50d8030bf`
- C · `0b2a8302f4b452f3a40f0288f2af76beddf200951dd4567de3af7944ff5adb53`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`

## In ingresso

- [Contratto X21 · 0.2.0](../doc/X21.md) → confronta → Qui · `X21`
- [Scenario A · Riferimento](../scenario/SCENARIO-A.md) → include nel fronte → Qui · `SCENARIO-A`
- [Scenario B · Soglia di freccia più alta](../scenario/SCENARIO-B.md) → include nel fronte → Qui · `SCENARIO-B`
- [Staffa 405 · G1](LAYOUT-405.md) → ha come ultimo dominatore → Qui · `LAYOUT-405`
- [597 → 405 · Cambia la composizione del fronte](../review/REVIEW-405.md) → confronta → Qui · `REVIEW-405`
- [STACK-L · Staffa 597](../evidence/STACK-L.md) → integra → Qui · `STACK-L`
- [Verifica statica ereditata da G1](../evidence/STATIC-G1-A.md) → valuta → Qui · `STATIC-G1-A`
