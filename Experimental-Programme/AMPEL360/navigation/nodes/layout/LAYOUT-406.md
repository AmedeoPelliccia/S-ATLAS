[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 406 · G1

`AMPEL360/LAYOUT-406`

A dominata · B dominata · C esclusa

### Geometria G1

`0110100110` da R01 a R10. Nervature presenti: R02, R03, R05, R08, R09. Massa **157,685 g**. Indice di costo **180,868**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,50032023 | 0,04967977 | 96,25017 | 0 | — |
| B | Dominata | 0,50032023 | 0,14967977 | 96,25017 | 0 | — |
| C | Esclusa | 0,57536826 | -0,02536826 | 110,68769 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `(1,0306169502164837 ; 1,0992959531217197]`. Dominatori in A: 1. L’ultima geometria dominante è la 598. Al limite inferiore è ancora ammissibile. La candidata entra nel fronte solo oltre quel valore. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `c7c9831e10068e7311fbf5ac39c359cf1f7d6ac1a51ace536bc8e5b9422e6377`
- C · `0993b1f75e19d6f09ffe4049dacc1e99658592f56628cf66ab321900fa23f8c6`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 598 · G1](LAYOUT-598.md) · `LAYOUT-598`
