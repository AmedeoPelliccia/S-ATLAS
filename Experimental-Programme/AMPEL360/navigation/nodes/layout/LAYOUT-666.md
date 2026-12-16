[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 666 · G1

`AMPEL360/LAYOUT-666`

A sul fronte · B sul fronte · C esclusa

### Geometria G1

`0101100101` da R01 a R10. Nervature presenti: R02, R04, R05, R08, R10. Massa **160,932 g**. Indice di costo **156,479**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Sul fronte | 0,51429684 | 0,03570316 | 92,51278 | 0 | — |
| B | Sul fronte | 0,51429684 | 0,13570316 | 92,51278 | 0 | — |
| C | Esclusa | 0,59144136 | -0,04144136 | 106,38970 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `[1 ; 1,0694213148677647]`. Dominatori in A: 0. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `cacb39ca37ad82bd014da9906b2df9d65fdcc139c90b4050159b7c0ecc035c61`
- C · `bd8bccc33a28d72a1fb90407ed52113069d3c46d8051e62f363d57617ba73a5f`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`

## In ingresso

- [Scenario A · Riferimento](../scenario/SCENARIO-A.md) → include nel fronte → Qui · `SCENARIO-A`
- [Scenario B · Soglia di freccia più alta](../scenario/SCENARIO-B.md) → include nel fronte → Qui · `SCENARIO-B`
