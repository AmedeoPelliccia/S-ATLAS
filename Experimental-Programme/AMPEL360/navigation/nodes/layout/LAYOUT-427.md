[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 427 · G1

`AMPEL360/LAYOUT-427`

A dominata · B dominata · C esclusa

### Geometria G1

`1101010110` da R01 a R10. Nervature presenti: R01, R02, R04, R06, R08, R09. Massa **164,923 g**. Indice di costo **183,073**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,49194360 | 0,05805640 | 98,77363 | 0 | — |
| B | Dominata | 0,49194360 | 0,15805640 | 98,77363 | 0 | — |
| C | Esclusa | 0,56573514 | -0,01573514 | 113,58968 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 29. La 922 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `6c785e2f87cdd6433e044b5a11fb90402ee1c03c64a942bed8c923af05c3edf7`
- C · `92b8151574874076976762b43a99e0c464913ce0802f831734fa146fccc29491`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 922 · G1](LAYOUT-922.md) · `LAYOUT-922`
