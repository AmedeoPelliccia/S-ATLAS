[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 363 · G1

`AMPEL360/LAYOUT-363`

A dominata · B dominata · C esclusa

### Geometria G1

`1101011010` da R01 a R10. Nervature presenti: R01, R02, R04, R06, R07, R09. Massa **163,412 g**. Indice di costo **193,091**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,50382890 | 0,04617110 | 103,60592 | 0 | — |
| B | Dominata | 0,50382890 | 0,14617110 | 103,60592 | 0 | — |
| C | Esclusa | 0,57940323 | -0,02940323 | 119,14681 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 39. La 870 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `00a51bd4dc2cfc9c62ffb79b3c50456f3a975c933ce87e02c0ff1dbab0cd49ac`
- C · `30e1b18fccd5795d5fd270eeffeac4b3172fd8a5feec02d95ff17ae23a76b53c`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 870 · G1](LAYOUT-870.md) · `LAYOUT-870`
