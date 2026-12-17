[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 361 · G1

`AMPEL360/LAYOUT-361`

A sul fronte · B sul fronte · C esclusa

### Geometria G1

`1001011010` da R01 a R10. Nervature presenti: R01, R04, R06, R07, R09. Massa **157,831 g**. Indice di costo **178,463**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Sul fronte | 0,51684384 | 0,03315616 | 103,53457 | 0 | — |
| B | Sul fronte | 0,51684384 | 0,13315616 | 103,53457 | 0 | — |
| C | Esclusa | 0,59437042 | -0,04437042 | 119,06475 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `[1 ; 1,064151214800569]`. Dominatori in A: 0. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `37fb6e688947d161c24807e997653115eec2d122ab9743b3da61f199b36914c4`
- C · `425eab8d0d022282f3aa721408cc73615e70a70d6666193ad5a1e46f3c4dfb02`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`

## In ingresso

- [Scenario A · Riferimento](../scenario/SCENARIO-A.md) → include nel fronte → Qui · `SCENARIO-A`
- [Scenario B · Soglia di freccia più alta](../scenario/SCENARIO-B.md) → include nel fronte → Qui · `SCENARIO-B`
- [Staffa 358 · G1](LAYOUT-358.md) → ha come ultimo dominatore → Qui · `LAYOUT-358`
