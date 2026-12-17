[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 917 · G1

`AMPEL360/LAYOUT-917`

A dominata · B dominata · C esclusa

### Geometria G1

`1010100111` da R01 a R10. Nervature presenti: R01, R03, R05, R08, R09, R10. Massa **159,129 g**. Indice di costo **203,307**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,48724696 | 0,06275304 | 95,01346 | 0 | — |
| B | Dominata | 0,48724696 | 0,16275304 | 95,01346 | 0 | — |
| C | Esclusa | 0,56033400 | -0,01033400 | 109,26547 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 18. La 409 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `7e01b3a07e1d5809aad83558aa13291be5ee30adfef1e86899daca6b0364afce`
- C · `ff8b3bde83a75ffd2b862e08e4af296f0a59784574c5b4f392ea51a58038f2b7`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 409 · G1](LAYOUT-409.md) · `LAYOUT-409`
