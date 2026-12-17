[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 373 · G1

`AMPEL360/LAYOUT-373`

A dominata · B dominata · C esclusa

### Geometria G1

`1010111010` da R01 a R10. Nervature presenti: R01, R03, R05, R06, R07, R09. Massa **158,792 g**. Indice di costo **216,088**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,50404573 | 0,04595427 | 104,47541 | 0 | — |
| B | Dominata | 0,50404573 | 0,14595427 | 104,47541 | 0 | — |
| C | Esclusa | 0,57965259 | -0,02965259 | 120,14672 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 16. La 409 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `9212e217ebb335db8f4c7fcf4c6071222fe5215bafc4dd430ef5d131376ad2ce`
- C · `1d95916146374f6257452c83f7c3972cd19e2009fc07d53b79c569aedc0c0414`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 409 · G1](LAYOUT-409.md) · `LAYOUT-409`
