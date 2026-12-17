[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 679 · G1

`AMPEL360/LAYOUT-679`

A dominata · B dominata · C esclusa

### Geometria G1

`1110010101` da R01 a R10. Nervature presenti: R01, R02, R03, R06, R08, R10. Massa **164,480 g**. Indice di costo **188,785**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,50599120 | 0,04400880 | 79,98144 | 0 | — |
| B | Dominata | 0,50599120 | 0,14400880 | 79,98144 | 0 | — |
| C | Esclusa | 0,58188988 | -0,03188988 | 91,97866 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 37. La 922 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `f3054a655059201dc5f8aaf20f8d512ab6adcfb990add91c37c57536d3695ceb`
- C · `b4aa79c79fd8e67bcffbabd9facfe5545c8f43033ee76dbba312a785011f7f37`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 922 · G1](LAYOUT-922.md) · `LAYOUT-922`
