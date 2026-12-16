[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 357 · G1

`AMPEL360/LAYOUT-357`

A sul fronte · B sul fronte · C esclusa

### Geometria G1

`1010011010` da R01 a R10. Nervature presenti: R01, R03, R06, R07, R09. Massa **155,986 g**. Indice di costo **192,264**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Sul fronte | 0,52047851 | 0,02952149 | 104,02205 | 0 | — |
| B | Sul fronte | 0,52047851 | 0,12952149 | 104,02205 | 0 | — |
| C | Esclusa | 0,59855029 | -0,04855029 | 119,62536 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `[1 ; 1,056719896380597]`. Dominatori in A: 0. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `f7cc8edc802c30cb3207506b29e53d2a0d03df41571e8981e3cfef93518101a8`
- C · `72d46dbbaf46e9a3d91a340afa48fc76cf9cadb067260a01b937c46526a636b1`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`

## In ingresso

- [Scenario A · Riferimento](../scenario/SCENARIO-A.md) → include nel fronte → Qui · `SCENARIO-A`
- [Scenario B · Soglia di freccia più alta](../scenario/SCENARIO-B.md) → include nel fronte → Qui · `SCENARIO-B`
