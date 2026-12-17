[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 375 · G1

`AMPEL360/LAYOUT-375`

A dominata · B dominata · C esclusa

### Geometria G1

`1110111010` da R01 a R10. Nervature presenti: R01, R02, R03, R05, R06, R07, R09. Massa **164,373 g**. Indice di costo **233,215**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,47942806 | 0,07057194 | 104,51983 | 0 | — |
| B | Dominata | 0,47942806 | 0,17057194 | 104,51983 | 0 | — |
| C | Esclusa | 0,55134227 | -0,00134227 | 120,19781 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 77. La 886 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `d28e90d2d35be4ab519b59ec7dc2e7e4fd94b8b2f85c98cf26db45ea46a9d048`
- C · `58aaed71b171cac494434c384478c4b5bacf51b10f8f86fb25a878f68edd4a2b`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 886 · G1](LAYOUT-886.md) · `LAYOUT-886`
