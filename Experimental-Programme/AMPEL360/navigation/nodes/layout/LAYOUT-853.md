[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 853 · G1

`AMPEL360/LAYOUT-853`

A dominata · B dominata · C esclusa

### Geometria G1

`1010101011` da R01 a R10. Nervature presenti: R01, R03, R05, R07, R09, R10. Massa **157,618 g**. Indice di costo **210,825**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,51246881 | 0,03753119 | 95,33266 | 0 | — |
| B | Dominata | 0,51246881 | 0,13753119 | 95,33266 | 0 | — |
| C | Esclusa | 0,58933913 | -0,03933913 | 109,63256 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 10. La 421 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `cef8e89bd7bdb79853950c634aa7719f28a0d1a0b9ae921569e26d9c34fd6c47`
- C · `f944762e724648835578a9111c5045260ab37813d0c6703708ebfe4ecd794daf`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 421 · G1](LAYOUT-421.md) · `LAYOUT-421`
