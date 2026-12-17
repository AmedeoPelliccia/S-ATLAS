[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 661 · G1

`AMPEL360/LAYOUT-661`

A sul fronte · B sul fronte · C esclusa

### Geometria G1

`1010100101` da R01 a R10. Nervature presenti: R01, R03, R05, R08, R10. Massa **157,200 g**. Indice di costo **183,553**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Sul fronte | 0,53705059 | 0,01294941 | 95,03737 | 0 | — |
| B | Sul fronte | 0,53705059 | 0,11294941 | 95,03737 | 0 | — |
| C | Esclusa | 0,61760818 | -0,06760818 | 109,29297 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `[1 ; 1,0241120881669752]`. Dominatori in A: 0. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `88dee3801e0e813deaa6c4b6ccd8df75a31c888ef428fa63682852a03a9cc390`
- C · `30142359cedd1212516dc83c10a067a1a6aff0f1eb3744264e95cbad5b91743b`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`

## In ingresso

- [Scenario A · Riferimento](../scenario/SCENARIO-A.md) → include nel fronte → Qui · `SCENARIO-A`
- [Scenario B · Soglia di freccia più alta](../scenario/SCENARIO-B.md) → include nel fronte → Qui · `SCENARIO-B`
- [Staffa 613 · G1](LAYOUT-613.md) → ha come ultimo dominatore → Qui · `LAYOUT-613`
