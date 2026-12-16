[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 345 · G1

`AMPEL360/LAYOUT-345`

A sul fronte · B sul fronte · C esclusa

### Geometria G1

`1001101010` da R01 a R10. Nervature presenti: R01, R04, R05, R07, R09. Massa **156,132 g**. Indice di costo **190,359**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Sul fronte | 0,52643084 | 0,02356916 | 102,79283 | 0 | — |
| B | Sul fronte | 0,52643084 | 0,12356916 | 102,79283 | 0 | — |
| C | Esclusa | 0,60539546 | -0,05539546 | 118,21176 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `[1 ; 1,044771623873932]`. Dominatori in A: 0. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `2d2303404da429ff77d8eb71f9399ffdff971a3c68e26239bade82e374a27a37`
- C · `cce3e35f373863c4a16bca88e237baf5d3e265d0664b53a6b015e9bdec042b8d`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`

## In ingresso

- [Scenario A · Riferimento](../scenario/SCENARIO-A.md) → include nel fronte → Qui · `SCENARIO-A`
- [Scenario B · Soglia di freccia più alta](../scenario/SCENARIO-B.md) → include nel fronte → Qui · `SCENARIO-B`
