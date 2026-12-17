[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 423 · G1

`AMPEL360/LAYOUT-423`

A dominata · B dominata · C esclusa

### Geometria G1

`1110010110` da R01 a R10. Nervature presenti: R01, R02, R03, R06, R08, R09. Massa **163,079 g**. Indice di costo **199,374**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,48427217 | 0,06572783 | 99,18450 | 0 | — |
| B | Dominata | 0,48427217 | 0,16572783 | 99,18450 | 0 | — |
| C | Esclusa | 0,55691300 | -0,00691300 | 114,06217 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 48. La 921 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `59e6937ceaea9656ea3f2782853cf2da502ae4bf014dad63cfd3dc70b27cd45a`
- C · `5ad8c07e5845d370eb4e261bd38f74595da66a05df67cc4298189302300554ea`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 921 · G1](LAYOUT-921.md) · `LAYOUT-921`
