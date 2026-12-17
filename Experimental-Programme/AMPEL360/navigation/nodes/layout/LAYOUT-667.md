[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 667 · G1

`AMPEL360/LAYOUT-667`

A dominata · B dominata · C esclusa

### Geometria G1

`1101100101` da R01 a R10. Nervature presenti: R01, R02, R04, R05, R08, R10. Massa **164,626 g**. Indice di costo **189,380**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,49529333 | 0,05470667 | 80,92929 | 0 | — |
| B | Dominata | 0,49529333 | 0,15470667 | 80,92929 | 0 | — |
| C | Esclusa | 0,56958733 | -0,01958733 | 93,06868 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 39. La 922 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `8fda5f9b669935df5706287f500d944e4a258310c74ad4c0b9476a503e764065`
- C · `8cc1f2c2eff7b25ab0cdce6b178bd41bc9f48ebeae23f695223001a9c9e6cf47`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 922 · G1](LAYOUT-922.md) · `LAYOUT-922`
