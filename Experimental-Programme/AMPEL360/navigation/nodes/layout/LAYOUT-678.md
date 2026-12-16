[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 678 · G1

`AMPEL360/LAYOUT-678`

A dominata · B dominata · C esclusa

### Geometria G1

`0110010101` da R01 a R10. Nervature presenti: R02, R03, R06, R08, R10. Massa **160,786 g**. Indice di costo **158,384**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,51571962 | 0,03428038 | 87,10498 | 0 | — |
| B | Dominata | 0,51571962 | 0,13428038 | 87,10498 | 0 | — |
| C | Esclusa | 0,59307756 | -0,04307756 | 100,17072 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `(1,0443187408170502 ; 1,066470971753105]`. Dominatori in A: 1. L’ultima geometria dominante è la 681. Al limite inferiore è ancora ammissibile. La candidata entra nel fronte solo oltre quel valore. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `7ceca359f0e8a3015e4ad64071b8c2a114a702bb891441dc406805d88a50c2d0`
- C · `6ff624aa445f4f5869e88de6aadc6d8b495d8de5c5e0df9c24b259cbca0da3b3`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 681 · G1](LAYOUT-681.md) · `LAYOUT-681`
