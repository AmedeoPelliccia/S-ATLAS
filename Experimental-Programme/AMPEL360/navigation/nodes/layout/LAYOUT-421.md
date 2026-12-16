[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 421 · G1

`AMPEL360/LAYOUT-421`

A sul fronte · B sul fronte · C esclusa

### Geometria G1

`1010010110` da R01 a R10. Nervature presenti: R01, R03, R06, R08, R09. Massa **157,498 g**. Indice di costo **182,246**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Sul fronte | 0,50857848 | 0,04142152 | 99,15670 | 0 | — |
| B | Sul fronte | 0,50857848 | 0,14142152 | 99,15670 | 0 | — |
| C | Esclusa | 0,58486525 | -0,03486525 | 114,03021 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `[1 ; 1,0814456756893756]`. Dominatori in A: 0. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `2045508d4a239f219e3431737f78f2e3336bb5ab53fa6f3c4df4784b97c1dfa0`
- C · `bf2e359c3ba7fd3c26b1793fac0b17e10b4d43ab1754b59e60b9606adc180c71`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`

## In ingresso

- [Scenario A · Riferimento](../scenario/SCENARIO-A.md) → include nel fronte → Qui · `SCENARIO-A`
- [Scenario B · Soglia di freccia più alta](../scenario/SCENARIO-B.md) → include nel fronte → Qui · `SCENARIO-B`
- [Staffa 409 · G1](LAYOUT-409.md) → ha come ultimo dominatore → Qui · `LAYOUT-409`
- [Staffa 601 · G1](LAYOUT-601.md) → ha come ultimo dominatore → Qui · `LAYOUT-601`
- [Staffa 853 · G1](LAYOUT-853.md) → ha come ultimo dominatore → Qui · `LAYOUT-853`
