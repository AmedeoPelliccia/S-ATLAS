[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 634 · G1

`AMPEL360/LAYOUT-634`

A dominata · B dominata · C esclusa

### Geometria G1

`0101111001` da R01 a R10. Nervature presenti: R02, R04, R05, R06, R07, R10. Massa **163,925 g**. Indice di costo **180,924**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,49016693 | 0,05983307 | 90,18465 | 0 | — |
| B | Dominata | 0,49016693 | 0,15983307 | 90,18465 | 0 | — |
| C | Esclusa | 0,56369197 | -0,01369197 | 103,71235 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 25. La 922 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `d3e8de4d10a3bacf6994e6e04fcbb9923711d73716842456c94f0af7ed0c2616`
- C · `899dd0c52ac5750470e593372394e8098e621c1a99c057cc4edafbbe9e681f2f`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 922 · G1](LAYOUT-922.md) · `LAYOUT-922`
