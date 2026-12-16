[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 663 · G1

`AMPEL360/LAYOUT-663`

A dominata · B dominata · C esclusa

### Geometria G1

`1110100101` da R01 a R10. Nervature presenti: R01, R02, R03, R05, R08, R10. Massa **162,781 g**. Indice di costo **200,681**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,51206982 | 0,03793018 | 80,44378 | 0 | — |
| B | Dominata | 0,51206982 | 0,13793018 | 80,44378 | 0 | — |
| C | Esclusa | 0,58888029 | -0,03888029 | 92,51034 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 46. La 921 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `834e1f9b1b18920dad35c07d1b0f47fe5f607db1f98348c5b71b94aced8fcdf6`
- C · `960c83f9377d83d58f04ab2cf5c5408d69be6d921402194a4ccd175a2a3155a2`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 921 · G1](LAYOUT-921.md) · `LAYOUT-921`
