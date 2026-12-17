[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 681 · G1

`AMPEL360/LAYOUT-681`

A sul fronte · B sul fronte · C esclusa

### Geometria G1

`1001010101` da R01 a R10. Nervature presenti: R01, R04, R06, R08, R10. Massa **160,744 g**. Indice di costo **157,857**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Sul fronte | 0,52665913 | 0,02334087 | 88,46503 | 0 | — |
| B | Sul fronte | 0,52665913 | 0,12334087 | 88,46503 | 0 | — |
| C | Esclusa | 0,60565800 | -0,05565800 | 101,73478 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `[1 ; 1,0443187408170502]`. Dominatori in A: 0. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `83ac2f9414a9111f30db873b2658f9e2887c864101d18f4ef88316f8114c1860`
- C · `a7551877eb1d0a17b6c10b8396d514c2a1e08b3b6ec372cbf94cd72c6079e6fc`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`

## In ingresso

- [Scenario A · Riferimento](../scenario/SCENARIO-A.md) → include nel fronte → Qui · `SCENARIO-A`
- [Scenario B · Soglia di freccia più alta](../scenario/SCENARIO-B.md) → include nel fronte → Qui · `SCENARIO-B`
- [Staffa 678 · G1](LAYOUT-678.md) → ha come ultimo dominatore → Qui · `LAYOUT-678`
