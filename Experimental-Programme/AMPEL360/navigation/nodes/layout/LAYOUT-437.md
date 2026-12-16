[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 437 · G1

`AMPEL360/LAYOUT-437`

A dominata · B dominata · C esclusa

### Geometria G1

`1010110110` da R01 a R10. Nervature presenti: R01, R03, R05, R06, R08, R09. Massa **160,303 g**. Indice di costo **208,570**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,48154637 | 0,06845363 | 98,88331 | 0 | — |
| B | Dominata | 0,48154637 | 0,16845363 | 98,88331 | 0 | — |
| C | Esclusa | 0,55377832 | -0,00377832 | 113,71581 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 29. La 869 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `c1595ea1ed2fdee4816d0d2df9c58867af77f07961dc8dcd2f705023ffeef922`
- C · `608dfa78bd9b73b8a693dd96c6fba03ab6852ac7b2eb1e807dc7ee8c597e3ace`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 869 · G1](LAYOUT-869.md) · `LAYOUT-869`
