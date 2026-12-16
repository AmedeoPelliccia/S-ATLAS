[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 410 · G1

`AMPEL360/LAYOUT-410`

A dominata · B dominata · C esclusa

### Geometria G1

`0101100110` da R01 a R10. Nervature presenti: R02, R04, R05, R08, R09. Massa **159,530 g**. Indice di costo **167,068**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,49293880 | 0,05706120 | 96,17794 | 0 | — |
| B | Dominata | 0,49293880 | 0,15706120 | 96,17794 | 0 | — |
| C | Esclusa | 0,56687962 | -0,01687962 | 110,60463 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `(1,0464465167427752 ; 1,1157571622283142]`. Dominatori in A: 1. L’ultima geometria dominante è la 602. Al limite inferiore è ancora ammissibile. La candidata entra nel fronte solo oltre quel valore. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `2fb096deae5aa5ea20acf9d1dd4be6b53240406fd2bc9bf6715519276d5ced4a`
- C · `2582d23b9c69eabe4ae33106f089f16dbd98a8297ded619689dda02759b3005e`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 602 · G1](LAYOUT-602.md) · `LAYOUT-602`

## In ingresso

- [Staffa 858 · G1](LAYOUT-858.md) → ha come ultimo dominatore → Qui · `LAYOUT-858`
- [Staffa 874 · G1](LAYOUT-874.md) → ha come ultimo dominatore → Qui · `LAYOUT-874`
- [Staffa 922 · G1](LAYOUT-922.md) → ha come ultimo dominatore → Qui · `LAYOUT-922`
- [Staffa 937 · G1](LAYOUT-937.md) → ha come ultimo dominatore → Qui · `LAYOUT-937`
