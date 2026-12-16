[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 374 · G1

`AMPEL360/LAYOUT-374`

A dominata · B dominata · C esclusa

### Geometria G1

`0110111010` da R01 a R10. Nervature presenti: R02, R03, R05, R06, R07, R09. Massa **160,678 g**. Indice di costo **202,814**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,48949747 | 0,06050253 | 104,51582 | 0 | — |
| B | Dominata | 0,48949747 | 0,16050253 | 104,51582 | 0 | — |
| C | Esclusa | 0,56292209 | -0,01292209 | 120,19320 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 27. La 857 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `27a137accac4f563a411a8d94714a15e0f2d7d55c8469e07b786e0d3030c4802`
- C · `b6906f470b20dc12255789a396a0c7c7407de99cf48b2e01a14c5623f84484c2`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 857 · G1](LAYOUT-857.md) · `LAYOUT-857`
