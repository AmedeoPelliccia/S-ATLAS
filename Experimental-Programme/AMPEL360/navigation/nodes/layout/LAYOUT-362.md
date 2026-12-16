[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 362 · G1

`AMPEL360/LAYOUT-362`

A sul fronte · B sul fronte · C esclusa

### Geometria G1

`0101011010` da R01 a R10. Nervature presenti: R02, R04, R06, R07, R09. Massa **159,718 g**. Indice di costo **160,190**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Sul fronte | 0,52336530 | 0,02663470 | 103,61252 | 0 | — |
| B | Sul fronte | 0,52336530 | 0,12663470 | 103,61252 | 0 | — |
| C | Esclusa | 0,60187009 | -0,05187009 | 119,15439 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `[1 ; 1,0508912226884775]`. Dominatori in A: 0. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `573f7ad4aa5f28a9c6ede21be81a08d38cac64946d16190dd1fd2aeefdb4fc64`
- C · `bc6e143a3e994890f500a05482e44a1ba29052e0841292dbce428a4cafb61bbd`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`

## In ingresso

- [Scenario A · Riferimento](../scenario/SCENARIO-A.md) → include nel fronte → Qui · `SCENARIO-A`
- [Scenario B · Soglia di freccia più alta](../scenario/SCENARIO-B.md) → include nel fronte → Qui · `SCENARIO-B`
