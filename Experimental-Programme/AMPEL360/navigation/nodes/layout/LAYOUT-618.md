[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 618 · G1

`AMPEL360/LAYOUT-618`

A sul fronte · B sul fronte · C esclusa

### Geometria G1

`0101011001` da R01 a R10. Nervature presenti: R02, R04, R06, R07, R10. Massa **161,120 g**. Indice di costo **154,601**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Sul fronte | 0,51682618 | 0,03317382 | 90,25514 | 0 | — |
| B | Sul fronte | 0,51682618 | 0,13317382 | 90,25514 | 0 | — |
| C | Esclusa | 0,59435011 | -0,04435011 | 103,79341 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `[1 ; 1,0641875681603201]`. Dominatori in A: 0. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `fd643e5cbc3a6a1d4c7b8406f361f84e6a958a13879dc47128484d74cd3cd421`
- C · `33d91bafabb4fd6d3ef82fac00296520ee7c1a516486fec3caca8ececdbccfe6`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`

## In ingresso

- [Scenario A · Riferimento](../scenario/SCENARIO-A.md) → include nel fronte → Qui · `SCENARIO-A`
- [Scenario B · Soglia di freccia più alta](../scenario/SCENARIO-B.md) → include nel fronte → Qui · `SCENARIO-B`
