[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 347 · G1

`AMPEL360/LAYOUT-347`

A dominata · B dominata · C esclusa

### Geometria G1

`1101101010` da R01 a R10. Nervature presenti: R01, R02, R04, R05, R07, R09. Massa **161,713 g**. Indice di costo **204,987**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,51372559 | 0,03627441 | 102,85967 | 0 | — |
| B | Dominata | 0,51372559 | 0,13627441 | 102,85967 | 0 | — |
| C | Esclusa | 0,59078442 | -0,04078442 | 118,28861 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 43. La 921 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `48480e78f4132da3280285db91da38fd29974d6e5177beb982b7c2d68856255b`
- C · `4ed3bd1bc1342faf1e82fe142125023a5ae571a0991089b46e574b700b2d6f8b`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 921 · G1](LAYOUT-921.md) · `LAYOUT-921`
