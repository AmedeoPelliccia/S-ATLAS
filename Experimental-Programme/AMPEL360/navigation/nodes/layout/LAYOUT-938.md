[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 938 · G1

`AMPEL360/LAYOUT-938`

A dominata · B dominata · C esclusa

### Geometria G1

`0101010111` da R01 a R10. Nervature presenti: R02, R04, R06, R08, R09, R10. Massa **164,560 g**. Indice di costo **159,337**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,48257402 | 0,06742598 | 90,48765 | 0 | — |
| B | Dominata | 0,48257402 | 0,16742598 | 90,48765 | 0 | — |
| C | Esclusa | 0,55496013 | -0,00496013 | 104,06080 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `(1,0754663053642006 ; 1,1397215236931912]`. Dominatori in A: 6. L’ultima geometria dominante è la 426. Al limite inferiore è ancora ammissibile. La candidata entra nel fronte solo oltre quel valore. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `48ef2a49eaaeee7cd3790ca3012c65343260111a602353f56be60e46e1047903`
- C · `089f3b7bef3b6341dda2e4abf2af244755e5505e8f6ae8113b81577b0535192d`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 426 · G1](LAYOUT-426.md) · `LAYOUT-426`

## In ingresso

- [Staffa 698 · G1](LAYOUT-698.md) → ha come ultimo dominatore → Qui · `LAYOUT-698`
