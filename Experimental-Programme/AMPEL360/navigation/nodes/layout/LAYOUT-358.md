[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 358 · G1

`AMPEL360/LAYOUT-358`

A dominata · B dominata · C esclusa

### Geometria G1

`0110011010` da R01 a R10. Nervature presenti: R02, R03, R06, R07, R09. Massa **157,873 g**. Indice di costo **178,991**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,50604431 | 0,04395569 | 104,06390 | 0 | — |
| B | Dominata | 0,50604431 | 0,14395569 | 104,06390 | 0 | — |
| C | Esclusa | 0,58195096 | -0,03195096 | 119,67348 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `(1,064151214800569 ; 1,0868613473784985]`. Dominatori in A: 1. L’ultima geometria dominante è la 361. Al limite inferiore è ancora ammissibile. La candidata entra nel fronte solo oltre quel valore. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `8331ad0a2b25a53667d57412becf81c4f08306316546168406ba68cd7c93f2db`
- C · `8362772bde153632209c157a129f7a026d9bd6c04ceb47e0455e84e29c02f12f`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 361 · G1](LAYOUT-361.md) · `LAYOUT-361`
