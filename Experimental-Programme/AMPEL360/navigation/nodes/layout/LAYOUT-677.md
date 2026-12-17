[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 677 · G1

`AMPEL360/LAYOUT-677`

A sul fronte · B sul fronte · C esclusa

### Geometria G1

`1010010101` da R01 a R10. Nervature presenti: R01, R03, R06, R08, R10. Massa **158,899 g**. Indice di costo **171,658**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Sul fronte | 0,53030439 | 0,01969561 | 97,01115 | 0 | — |
| B | Sul fronte | 0,53030439 | 0,11969561 | 97,01115 | 0 | — |
| C | Esclusa | 0,60985005 | -0,05985005 | 111,56283 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `[1 ; 1,0371401983446873]`. Dominatori in A: 0. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `33c40ff28e8192af60302602a3fef0af2f91011eab3f305605141ed8fb51a33b`
- C · `3c277720b3e5b48bab5cc5a2e0ea03fac513f74b70e2420b972de141a4ae7eaf`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`

## In ingresso

- [Scenario A · Riferimento](../scenario/SCENARIO-A.md) → include nel fronte → Qui · `SCENARIO-A`
- [Scenario B · Soglia di freccia più alta](../scenario/SCENARIO-B.md) → include nel fronte → Qui · `SCENARIO-B`
- [Staffa 665 · G1](LAYOUT-665.md) → ha come ultimo dominatore → Qui · `LAYOUT-665`
