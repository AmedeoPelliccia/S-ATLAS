[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 619 · G1

`AMPEL360/LAYOUT-619`

A dominata · B dominata · C esclusa

### Geometria G1

`1101011001` da R01 a R10. Nervature presenti: R01, R02, R04, R06, R07, R10. Massa **164,814 g**. Indice di costo **187,502**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,49724736 | 0,05275264 | 90,24316 | 0 | — |
| B | Dominata | 0,49724736 | 0,15275264 | 90,24316 | 0 | — |
| C | Esclusa | 0,57183446 | -0,02183446 | 103,77964 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 38. La 922 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `65205f65fbe1b7cf98f1178f1161372d329cf210bc2e66336bb9b1367ca0483a`
- C · `89cb29c806a2776165d7dcc50cd9e942f1949b956e52598d09975f218d8cea2c`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 922 · G1](LAYOUT-922.md) · `LAYOUT-922`
