[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 346 · G1

`AMPEL360/LAYOUT-346`

A sul fronte · B sul fronte · C esclusa

### Geometria G1

`0101101010` da R01 a R10. Nervature presenti: R02, R04, R05, R07, R09. Massa **158,019 g**. Indice di costo **172,085**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Sul fronte | 0,53269098 | 0,01730902 | 102,88334 | 0 | — |
| B | Sul fronte | 0,53269098 | 0,11730902 | 102,88334 | 0 | — |
| C | Esclusa | 0,61259462 | -0,06259462 | 118,31584 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `[1 ; 1,0324935548127214]`. Dominatori in A: 0. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `7b070eb92a210ab6d402b968a55fbbfa85383875b9293c555d84bff674650450`
- C · `f7535177447f927da461a19a0bd2599bf155fda5a303710b1dd6034ef8433ad1`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`

## In ingresso

- [Scenario A · Riferimento](../scenario/SCENARIO-A.md) → include nel fronte → Qui · `SCENARIO-A`
- [Scenario B · Soglia di freccia più alta](../scenario/SCENARIO-B.md) → include nel fronte → Qui · `SCENARIO-B`
