[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 425 · G1

`AMPEL360/LAYOUT-425`

A sul fronte · B sul fronte · C esclusa

### Geometria G1

`1001010110` da R01 a R10. Nervature presenti: R01, R04, R06, R08, R09. Massa **159,342 g**. Indice di costo **168,446**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Sul fronte | 0,50493260 | 0,04506740 | 98,70454 | 0 | — |
| B | Sul fronte | 0,50493260 | 0,14506740 | 98,70454 | 0 | — |
| C | Esclusa | 0,58067248 | -0,03067248 | 113,51023 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `[1 ; 1,0892542986566243]`. Dominatori in A: 0. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `87ef2e30e3eb9d8f6867c4ef7c43d278d2c2b9be5cdb249818fc0ab9d358b152`
- C · `45aaa2ad9fbdbe99f91a0540cde11fd9593f2ff098590d3b26a0dd37a9b122ef`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`

## In ingresso

- [Scenario A · Riferimento](../scenario/SCENARIO-A.md) → include nel fronte → Qui · `SCENARIO-A`
- [Scenario B · Soglia di freccia più alta](../scenario/SCENARIO-B.md) → include nel fronte → Qui · `SCENARIO-B`
- [Staffa 422 · G1](LAYOUT-422.md) → ha come ultimo dominatore → Qui · `LAYOUT-422`
