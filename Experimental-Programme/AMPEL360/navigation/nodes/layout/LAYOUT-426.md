[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 426 · G1

`AMPEL360/LAYOUT-426`

A sul fronte · B sul fronte · C esclusa

### Geometria G1

`0101010110` da R01 a R10. Nervature presenti: R02, R04, R06, R08, R09. Massa **161,229 g**. Indice di costo **150,172**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Sul fronte | 0,51140607 | 0,03859393 | 98,76190 | 0 | — |
| B | Sul fronte | 0,51140607 | 0,13859393 | 98,76190 | 0 | — |
| C | Esclusa | 0,58811698 | -0,03811698 | 113,57619 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `[1 ; 1,0754663053642006]`. Dominatori in A: 0. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `b9ec0898ca7823d1a1a303b5f6b9f9ae85ffeed6e949bd0e1f6150b567c588a5`
- C · `518513697a35a317bc9ff4b86358ed7434d343eac5a33eeeeb7945426396afd1`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`

## In ingresso

- [Scenario A · Riferimento](../scenario/SCENARIO-A.md) → include nel fronte → Qui · `SCENARIO-A`
- [Scenario B · Soglia di freccia più alta](../scenario/SCENARIO-B.md) → include nel fronte → Qui · `SCENARIO-B`
- [Staffa 938 · G1](LAYOUT-938.md) → ha come ultimo dominatore → Qui · `LAYOUT-938`
