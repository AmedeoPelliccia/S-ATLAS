[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 378 · G1

`AMPEL360/LAYOUT-378`

A dominata · B dominata · C esclusa

### Geometria G1

`0101111010` da R01 a R10. Nervature presenti: R02, R04, R05, R06, R07, R09. Massa **162,523 g**. Indice di costo **186,513**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,49663362 | 0,05336638 | 104,19770 | 0 | — |
| B | Dominata | 0,49663362 | 0,15336638 | 104,19770 | 0 | — |
| C | Esclusa | 0,57112867 | -0,02112867 | 119,82735 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 26. La 409 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `a5e1b230bcf170841cb2c484a71c038114350551ffb86cab357989e9eae5fd94`
- C · `ddf50975a18ad4734624f313b03151a35582c97ef5652e11ff17d11c86b1aad4`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 409 · G1](LAYOUT-409.md) · `LAYOUT-409`
