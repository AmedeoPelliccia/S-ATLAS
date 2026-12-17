[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 606 · G1

`AMPEL360/LAYOUT-606`

A esclusa · B esclusa · C esclusa

### Geometria G1

`0111101001` da R01 a R10. Nervature presenti: R02, R03, R04, R05, R07, R10. Massa **162,708 g**. Indice di costo **196,133**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Esclusa | 0,50271939 | 0,04728061 | 93,16374 | 1 | accesso |
| B | Esclusa | 0,50271939 | 0,14728061 | 93,16374 | 1 | accesso |
| C | Esclusa | 0,57812730 | -0,02812730 | 107,13831 | 1 | freccia, accesso |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

Esclusa già in A. A vincoli invariati, aumentare i carichi proporzionalmente non può renderla ammissibile. La soglia diversa di B richiede un confronto separato.

### Impronte SHA-256 delle risposte

- A e B · `f64dd4dbc17f48fb9209d3b6cf991f94c07c8689d89e25613ec202a3b38cb9e3`
- C · `2a9311046bd40eb59f970d6948b2d9c98f78b7dbd42734b512f55290e2e2dd81`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
