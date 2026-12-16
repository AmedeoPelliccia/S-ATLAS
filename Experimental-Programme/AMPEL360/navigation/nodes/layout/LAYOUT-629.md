[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 629 · G1

`AMPEL360/LAYOUT-629`

A dominata · B dominata · C esclusa

### Geometria G1

`1010111001` da R01 a R10. Nervature presenti: R01, R03, R05, R06, R07, R10. Massa **160,194 g**. Indice di costo **210,499**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,49768243 | 0,05231757 | 95,62943 | 0 | — |
| B | Dominata | 0,49768243 | 0,15231757 | 95,62943 | 0 | — |
| C | Esclusa | 0,57233480 | -0,02233480 | 109,97384 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 29. La 869 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `10eb302cabada10488ebeb4716f59a2067909ff160fb7c55f19d14ea5da2f9c7`
- C · `0ae80bd0fb07f6e29e64baf33cb89777edb2b1b08f1e5d4926d30c912820471b`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 869 · G1](LAYOUT-869.md) · `LAYOUT-869`
