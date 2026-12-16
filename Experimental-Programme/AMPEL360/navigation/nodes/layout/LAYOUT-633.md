[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 633 · G1

`AMPEL360/LAYOUT-633`

A dominata · B dominata · C esclusa

### Geometria G1

`1001111001` da R01 a R10. Nervature presenti: R01, R04, R05, R06, R07, R10. Massa **162,038 g**. Indice di costo **199,198**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,48403066 | 0,06596934 | 88,36203 | 0 | — |
| B | Dominata | 0,48403066 | 0,16596934 | 88,36203 | 0 | — |
| C | Esclusa | 0,55663526 | -0,00663526 | 101,61633 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 38. La 921 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `5a3750cb7950f23d9610d6e2c47a2c2bb9d79db8e86e20dc93d47fabb8e613d2`
- C · `2d0c3ca2ebeb369692031c6d6a42f92c82fedf8a334fc8904da314b3e2c1428d`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 921 · G1](LAYOUT-921.md) · `LAYOUT-921`
