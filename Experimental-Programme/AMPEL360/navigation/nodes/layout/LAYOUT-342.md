[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 342 · G1

`AMPEL360/LAYOUT-342`

A sul fronte · B sul fronte · C esclusa

### Geometria G1

`0110101010` da R01 a R10. Nervature presenti: R02, R03, R05, R07, R09. Massa **156,174 g**. Indice di costo **185,886**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Sul fronte | 0,54066439 | 0,00933561 | 103,11901 | 0 | — |
| B | Sul fronte | 0,54066439 | 0,10933561 | 103,11901 | 0 | — |
| C | Esclusa | 0,62176405 | -0,07176405 | 118,58686 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `[1 ; 1,0172669246553483]`. Dominatori in A: 0. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `8e925466222657bcbae2c57423188980162c3e2e672034fb9f120c51ad37496f`
- C · `a0dd9f182e39feade3c161065525e198e1bb640bb807e56cae7720fff467d364`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`

## In ingresso

- [Scenario A · Riferimento](../scenario/SCENARIO-A.md) → include nel fronte → Qui · `SCENARIO-A`
- [Scenario B · Soglia di freccia più alta](../scenario/SCENARIO-B.md) → include nel fronte → Qui · `SCENARIO-B`
