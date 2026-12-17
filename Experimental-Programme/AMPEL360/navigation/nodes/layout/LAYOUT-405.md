[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 405 · G1

`AMPEL360/LAYOUT-405`

A dominata · B dominata · C esclusa

### Geometria G1

`1010100110` da R01 a R10. Nervature presenti: R01, R03, R05, R08, R09. Massa **155,798 g**. Indice di costo **194,142**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,51560322 | 0,03439678 | 96,21082 | 0 | — |
| B | Dominata | 0,51560322 | 0,13439678 | 96,21082 | 0 | — |
| C | Esclusa | 0,59294370 | -0,04294370 | 110,64244 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `(1,0022918594695118 ; 1,066711722452718]`. Dominatori in A: 1. L’ultima geometria dominante è la 597. Al limite inferiore è ancora ammissibile. La candidata entra nel fronte solo oltre quel valore. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `511d5a0c34e375c90e6ce5c238f134252084747579e502aea68072205033da71`
- C · `e7dfab4bd7ced74326abfbe16f0c53ef12d6d625872fe6f54db9876f08b85d4a`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 597 · G1](LAYOUT-597.md) · `LAYOUT-597`

## In ingresso

- [597 → 405 · Cambia la composizione del fronte](../review/REVIEW-405.md) → riesamina → Qui · `REVIEW-405`
