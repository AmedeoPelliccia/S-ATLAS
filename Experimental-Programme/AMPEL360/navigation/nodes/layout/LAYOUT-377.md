[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 377 · G1

`AMPEL360/LAYOUT-377`

A dominata · B dominata · C esclusa

### Geometria G1

`1001111010` da R01 a R10. Nervature presenti: R01, R04, R05, R06, R07, R09. Massa **160,637 g**. Indice di costo **204,787**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,49057065 | 0,05942935 | 104,11919 | 0 | — |
| B | Dominata | 0,49057065 | 0,15942935 | 104,11919 | 0 | — |
| C | Esclusa | 0,56415625 | -0,01415625 | 119,73707 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 29. La 869 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `df210f912d6bacacb2cd389d06930b0c8563a643b01a1a9cbb870661ca8655a3`
- C · `bb2bf4535f0a0a60f855d84149417b374759211d2a47227c9d8614f4526d814c`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 869 · G1](LAYOUT-869.md) · `LAYOUT-869`
