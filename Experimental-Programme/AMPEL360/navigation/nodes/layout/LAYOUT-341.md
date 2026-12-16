[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 341 · G1

`AMPEL360/LAYOUT-341`

A esclusa · B sul fronte · C esclusa

### Geometria G1

`1010101010` da R01 a R10. Nervature presenti: R01, R03, R05, R07, R09. Massa **154,287 g**. Indice di costo **199,160**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Esclusa | 0,55578939 | -0,00578939 | 103,04595 | 0 | freccia |
| B | Sul fronte | 0,55578939 | 0,09421061 | 103,04595 | 0 | — |
| C | Esclusa | 0,63915780 | -0,08915780 | 118,50284 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

Esclusa già in A. A vincoli invariati, aumentare i carichi proporzionalmente non può renderla ammissibile. La soglia diversa di B richiede un confronto separato.

### Impronte SHA-256 delle risposte

- A e B · `119a7a88c7a68b0159952445bea21fe1bb11ec0a55f53ce37d73331afa6f04da`
- C · `02c9e4805b870f49a16cafefb7b5791696d3517b5ce03c9c1ebf1d48074113f1`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`

## In ingresso

- [Scenario B · Soglia di freccia più alta](../scenario/SCENARIO-B.md) → include nel fronte → Qui · `SCENARIO-B`
- [341 · Riaprire una scelta quando cambia la soglia](../review/REVIEW-341.md) → riesamina → Qui · `REVIEW-341`
