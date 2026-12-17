[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 422 · G1

`AMPEL360/LAYOUT-422`

A dominata · B dominata · C esclusa

### Geometria G1

`0110010110` da R01 a R10. Nervature presenti: R02, R03, R06, R08, R09. Massa **159,384 g**. Indice di costo **168,973**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,49393975 | 0,05606025 | 99,15941 | 0 | — |
| B | Dominata | 0,49393975 | 0,15606025 | 99,15941 | 0 | — |
| C | Esclusa | 0,56803071 | -0,01803071 | 114,03332 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `(1,0892542986566243 ; 1,1134961343798708]`. Dominatori in A: 1. L’ultima geometria dominante è la 425. Al limite inferiore è ancora ammissibile. La candidata entra nel fronte solo oltre quel valore. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `2051bf8c4348b3017dd3d0a5514270c6ce3b234cb01e1dbb5dce37f7e1127bf1`
- C · `3020b14e06b08ab3bb637cf789bbc2da027066ad749b4d93e4b6cabeda7a3540`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 425 · G1](LAYOUT-425.md) · `LAYOUT-425`
