[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 407 · G1

`AMPEL360/LAYOUT-407`

A dominata · B dominata · C esclusa

### Geometria G1

`1110100110` da R01 a R10. Nervature presenti: R01, R02, R03, R05, R08, R09. Massa **161,379 g**. Indice di costo **211,270**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,49063878 | 0,05936122 | 96,25121 | 0 | — |
| B | Dominata | 0,49063878 | 0,15936122 | 96,25121 | 0 | — |
| C | Esclusa | 0,56423460 | -0,01423460 | 110,68889 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 46. La 921 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `754b19f519ae2f7f8b63b807f4faebfe0dce630d202fb4f2a74dc6844e61ab65`
- C · `403d751f6f982ddbe334fced288c59563774b565b5a434ecae5d0b4dc0a6ea56`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 921 · G1](LAYOUT-921.md) · `LAYOUT-921`
