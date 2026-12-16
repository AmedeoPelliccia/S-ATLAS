[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 854 · G1

`AMPEL360/LAYOUT-854`

A dominata · B dominata · C esclusa

### Geometria G1

`0110101011` da R01 a R10. Nervature presenti: R02, R03, R05, R07, R09, R10. Massa **159,505 g**. Indice di costo **197,551**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,49735448 | 0,05264552 | 87,49376 | 0 | — |
| B | Dominata | 0,49735448 | 0,15264552 | 87,49376 | 0 | — |
| C | Esclusa | 0,57195765 | -0,02195765 | 100,61782 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 23. La 409 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `ac7dd0bb3efc001f9752165712d33a851a9dd62d2a691c852a6dd2b3db1f4f7c`
- C · `a1841a7d2ae7c1b3876c1502fa2375b6340403af53f583edb05a3310a0dc5309`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 409 · G1](LAYOUT-409.md) · `LAYOUT-409`
