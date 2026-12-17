[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 682 · G1

`AMPEL360/LAYOUT-682`

A sul fronte · B sul fronte · C esclusa

### Geometria G1

`0101010101` da R01 a R10. Nervature presenti: R02, R04, R06, R08, R10. Massa **162,631 g**. Indice di costo **139,583**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Sul fronte | 0,53321912 | 0,01678088 | 90,50462 | 0 | — |
| B | Sul fronte | 0,53321912 | 0,11678088 | 90,50462 | 0 | — |
| C | Esclusa | 0,61320199 | -0,06320199 | 104,08032 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `[1 ; 1,031470881305903]`. Dominatori in A: 0. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `f65f64d95a4614b0d41b0a7fe8b9d22ceb773f968318f8098e90c742450b991b`
- C · `217112a92e55a3cf55cfcfc60b76ab82e5eda1e6bffc1a821f13effda8e49aba`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`

## In ingresso

- [Contratto X21 · 0.2.0](../doc/X21.md) → confronta → Qui · `X21`
- [Scenario A · Riferimento](../scenario/SCENARIO-A.md) → include nel fronte → Qui · `SCENARIO-A`
- [Scenario B · Soglia di freccia più alta](../scenario/SCENARIO-B.md) → include nel fronte → Qui · `SCENARIO-B`
- [STACK-I · Staffa 682](../evidence/STACK-I.md) → integra → Qui · `STACK-I`
- [Verifica statica ereditata da G1](../evidence/STATIC-G1-A.md) → valuta → Qui · `STATIC-G1-A`
