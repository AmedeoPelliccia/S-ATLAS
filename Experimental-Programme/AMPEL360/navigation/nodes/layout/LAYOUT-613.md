[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 613 · G1

`AMPEL360/LAYOUT-613`

A dominata · B dominata · C esclusa

### Geometria G1

`1010011001` da R01 a R10. Nervature presenti: R01, R03, R06, R07, R10. Massa **157,388 g**. Indice di costo **186,675**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,51405665 | 0,03594335 | 97,06565 | 0 | — |
| B | Dominata | 0,51405665 | 0,13594335 | 97,06565 | 0 | — |
| C | Esclusa | 0,59116514 | -0,04116514 | 111,62550 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `(1,0241120881669752 ; 1,0699209992181165]`. Dominatori in A: 2. L’ultima geometria dominante è la 661. Al limite inferiore è ancora ammissibile. La candidata entra nel fronte solo oltre quel valore. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `015e5643b4b266bd26751ac9e92d08cb213028e6fd596355ef4248b98d94d609`
- C · `4316568d3b42a88cca71ab5bc1f0ca8d3b5f9fccee50677cd9156704dec81ca1`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 661 · G1](LAYOUT-661.md) · `LAYOUT-661`
