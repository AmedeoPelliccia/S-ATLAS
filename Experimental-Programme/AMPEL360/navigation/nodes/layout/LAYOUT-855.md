[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 855 · G1

`AMPEL360/LAYOUT-855`

A dominata · B dominata · C esclusa

### Geometria G1

`1110101011` da R01 a R10. Nervature presenti: R01, R02, R03, R05, R07, R09, R10. Massa **163,199 g**. Indice di costo **227,953**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,48764185 | 0,06235815 | 87,47805 | 0 | — |
| B | Dominata | 0,48764185 | 0,16235815 | 87,47805 | 0 | — |
| C | Esclusa | 0,56078813 | -0,01078813 | 100,59975 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 67. La 921 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `315a08f53267a85aa64a44907d53bf7e37b990bc9bbd5064519f1a8de5be0bdd`
- C · `a68c26b8c562c47cb0f6dd42511c2fdfa36476b18c20607d73aaed0545e33c50`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 921 · G1](LAYOUT-921.md) · `LAYOUT-921`
