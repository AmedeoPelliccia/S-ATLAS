[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 870 · G1

`AMPEL360/LAYOUT-870`

A dominata · B dominata · C dominata

### Geometria G1

`0110011011` da R01 a R10. Nervature presenti: R02, R03, R06, R07, R09, R10. Massa **161,204 g**. Indice di costo **190,656**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,46331145 | 0,08668855 | 87,22767 | 0 | — |
| B | Dominata | 0,46331145 | 0,18668855 | 87,22767 | 0 | — |
| C | Dominata | 0,53280816 | 0,01719184 | 100,31182 | 0 | — |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 28. La 918 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `08282ca743f08e99632c9b09af7dbcc3d0c68eab8233caaa74665c1c85929247`
- C · `8a06660dd92a2d41ba5ce2fbcf781945c64a7e05dca3e865470c0752d2669c84`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 918 · G1](LAYOUT-918.md) · `LAYOUT-918`

## In ingresso

- [Staffa 363 · G1](LAYOUT-363.md) → ha come ultimo dominatore → Qui · `LAYOUT-363`
