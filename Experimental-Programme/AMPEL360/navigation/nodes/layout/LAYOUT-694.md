[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 694 · G1

`AMPEL360/LAYOUT-694`

A dominata · B dominata · C esclusa

### Geometria G1

`0110110101` da R01 a R10. Nervature presenti: R02, R03, R05, R06, R08, R10. Massa **163,591 g**. Indice di costo **184,707**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,48798353 | 0,06201647 | 85,56787 | 0 | — |
| B | Dominata | 0,48798353 | 0,16201647 | 85,56787 | 0 | — |
| C | Esclusa | 0,56118106 | -0,01118106 | 98,40305 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 28. La 922 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `5e32672eda0a6b2d05cce6df458ff12c874a2f5c62d74e4c89b2bfe2f134dba9`
- C · `d7bcb703d4bfbc656a4ed7c79c586bad42c3c8441543702ec1f71a91e2d267ed`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 922 · G1](LAYOUT-922.md) · `LAYOUT-922`
