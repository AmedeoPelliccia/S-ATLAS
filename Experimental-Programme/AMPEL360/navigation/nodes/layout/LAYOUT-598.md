[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 598 · G1

`AMPEL360/LAYOUT-598`

A sul fronte · B sul fronte · C esclusa

### Geometria G1

`0110101001` da R01 a R10. Nervature presenti: R02, R03, R05, R07, R10. Massa **157,576 g**. Indice di costo **180,297**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Sul fronte | 0,53366093 | 0,01633907 | 92,41975 | 0 | — |
| B | Sul fronte | 0,53366093 | 0,11633907 | 92,41975 | 0 | — |
| C | Esclusa | 0,61371007 | -0,06371007 | 106,28271 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `[1 ; 1,0306169502164837]`. Dominatori in A: 0. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `634bc94478eaed8289e1373b6a33b20b28f62c801be0fa1906811cf80aafd076`
- C · `5ea7635824588ed1bb452f773d2c2b71bfd53e1fea3c712d298368d88475064a`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`

## In ingresso

- [Scenario A · Riferimento](../scenario/SCENARIO-A.md) → include nel fronte → Qui · `SCENARIO-A`
- [Scenario B · Soglia di freccia più alta](../scenario/SCENARIO-B.md) → include nel fronte → Qui · `SCENARIO-B`
- [Staffa 406 · G1](LAYOUT-406.md) → ha come ultimo dominatore → Qui · `LAYOUT-406`
