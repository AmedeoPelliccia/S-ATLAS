[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 662 · G1

`AMPEL360/LAYOUT-662`

A sul fronte · B sul fronte · C esclusa

### Geometria G1

`0110100101` da R01 a R10. Nervature presenti: R02, R03, R05, R08, R10. Massa **159,087 g**. Indice di costo **170,280**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Sul fronte | 0,52181949 | 0,02818051 | 85,13941 | 0 | — |
| B | Sul fronte | 0,52181949 | 0,12818051 | 85,13941 | 0 | — |
| C | Esclusa | 0,60009242 | -0,05009242 | 97,91032 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `[1 ; 1,0540043169250195]`. Dominatori in A: 0. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `eed17ea3d5fa7de0b455bb4815e5a8e2b1192ba38e6ac5c28a73b5fbc44fc17a`
- C · `954d894dde003b466978822fa1aa93da4f030c592d2b9613f6252fc4b73a457e`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`

## In ingresso

- [Scenario A · Riferimento](../scenario/SCENARIO-A.md) → include nel fronte → Qui · `SCENARIO-A`
- [Scenario B · Soglia di freccia più alta](../scenario/SCENARIO-B.md) → include nel fronte → Qui · `SCENARIO-B`
- [Staffa 617 · G1](LAYOUT-617.md) → ha come ultimo dominatore → Qui · `LAYOUT-617`
