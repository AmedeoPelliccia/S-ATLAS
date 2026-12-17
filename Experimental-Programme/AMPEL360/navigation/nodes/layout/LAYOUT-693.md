[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 693 · G1

`AMPEL360/LAYOUT-693`

A dominata · B dominata · C esclusa

### Geometria G1

`1010110101` da R01 a R10. Nervature presenti: R01, R03, R05, R06, R08, R10. Massa **161,705 g**. Indice di costo **197,981**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,50271011 | 0,04728989 | 95,21076 | 0 | — |
| B | Dominata | 0,50271011 | 0,14728989 | 95,21076 | 0 | — |
| C | Esclusa | 0,57811662 | -0,02811662 | 109,49238 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 37. La 921 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `dcbbd4cd1644543dbe2e2827750aeee2e09ca4112cf22cd7274005b988c9ee05`
- C · `6bf617e40ffa3897cafbe296d9817c2ee8799374e0a3f42147b0cde8ef50b3c5`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 921 · G1](LAYOUT-921.md) · `LAYOUT-921`
