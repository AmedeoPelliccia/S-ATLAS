[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 615 · G1

`AMPEL360/LAYOUT-615`

A dominata · B dominata · C esclusa

### Geometria G1

`1110011001` da R01 a R10. Nervature presenti: R01, R02, R03, R06, R07, R10. Massa **162,969 g**. Indice di costo **203,803**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,48982358 | 0,06017642 | 88,80400 | 0 | — |
| B | Dominata | 0,48982358 | 0,16017642 | 88,80400 | 0 | — |
| C | Esclusa | 0,56329711 | -0,01329711 | 102,12460 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 51. La 921 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `fbe20e23f0eeeb2c4d6001fb7c587a7980086f072e30f422fe170fc1a81e47d7`
- C · `767f0322ee2a5e1507bcb41e2adcfd0dedbe5e6cb1edd885b1b9bdbd7eaba47c`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 921 · G1](LAYOUT-921.md) · `LAYOUT-921`
