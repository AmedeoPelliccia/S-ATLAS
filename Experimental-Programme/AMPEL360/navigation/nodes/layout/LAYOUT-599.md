[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 599 · G1

`AMPEL360/LAYOUT-599`

A dominata · B dominata · C esclusa

### Geometria G1

`1110101001` da R01 a R10. Nervature presenti: R01, R02, R03, R05, R07, R10. Massa **161,270 g**. Indice di costo **210,699**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,52390489 | 0,02609511 | 92,41646 | 0 | — |
| B | Dominata | 0,52390489 | 0,12609511 | 92,41646 | 0 | — |
| C | Esclusa | 0,60249062 | -0,05249062 | 106,27893 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 43. La 921 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `c16bcbc18d9146db4f461d11e5b434e5a4e7e4d17dcbc2e32bfb82b67447845f`
- C · `c48068639e4f47547a54f4e98c9321c1ed843a6582e9ee186308fb29518e8068`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 921 · G1](LAYOUT-921.md) · `LAYOUT-921`
