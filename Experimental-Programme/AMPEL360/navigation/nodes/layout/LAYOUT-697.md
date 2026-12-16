[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 697 · G1

`AMPEL360/LAYOUT-697`

A dominata · B dominata · C esclusa

### Geometria G1

`1001110101` da R01 a R10. Nervature presenti: R01, R04, R05, R06, R08, R10. Massa **163,550 g**. Indice di costo **186,680**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,48649849 | 0,06350151 | 88,84463 | 0 | — |
| B | Dominata | 0,48649849 | 0,16350151 | 88,84463 | 0 | — |
| C | Esclusa | 0,55947326 | -0,00947326 | 102,17133 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 33. La 922 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `78104e8be5908a197115d12e194baad4b087241fa1646706cb900eaf9a78bed0`
- C · `c8aec66fcc5921abdc4a87652116fcd001f0aec7292046d2aa9de9b9f136ff77`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 922 · G1](LAYOUT-922.md) · `LAYOUT-922`
