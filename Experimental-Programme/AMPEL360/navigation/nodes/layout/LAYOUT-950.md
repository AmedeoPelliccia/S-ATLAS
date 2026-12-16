[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 950 · G1

`AMPEL360/LAYOUT-950`

A dominata · B dominata · C dominata

### Geometria G1

`0110110111` da R01 a R10. Nervature presenti: R02, R03, R05, R06, R08, R09, R10. Massa **165,521 g**. Indice di costo **204,461**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,43772488 | 0,11227512 | 85,54911 | 0 | — |
| B | Dominata | 0,43772488 | 0,21227512 | 85,54911 | 0 | — |
| C | Dominata | 0,50338361 | 0,04661639 | 98,38147 | 0 | — |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 68. La 921 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `281a4b2e3b542387e1dde0d388c459856bffdbad6a381856be2a62df4e1130bb`
- C · `5e7ae68e390c992815fb6ce19e7f48d57bf8cba9af43473e8d32779ca712b0ae`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 921 · G1](LAYOUT-921.md) · `LAYOUT-921`

## In ingresso

- [Staffa 875 · G1](LAYOUT-875.md) → ha come ultimo dominatore → Qui · `LAYOUT-875`
