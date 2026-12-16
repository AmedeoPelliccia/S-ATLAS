[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 602 · G1

`AMPEL360/LAYOUT-602`

A sul fronte · B sul fronte · C esclusa

### Geometria G1

`0101101001` da R01 a R10. Nervature presenti: R02, R04, R05, R07, R10. Massa **159,421 g**. Indice di costo **166,496**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Sul fronte | 0,52558826 | 0,02441174 | 92,80374 | 0 | — |
| B | Sul fronte | 0,52558826 | 0,12441174 | 92,80374 | 0 | — |
| C | Esclusa | 0,60442649 | -0,05442649 | 106,72430 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `[1 ; 1,0464465167427752]`. Dominatori in A: 0. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `a18b03f9b69212c2ebcc54ae3c35ba798bb6bfd4f1eaaa8ac571f6ba998f8567`
- C · `1c3184a9901675a28f19ea2ccc10f672c55f80104c8965e2aea6e945fad33bdc`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`

## In ingresso

- [Scenario A · Riferimento](../scenario/SCENARIO-A.md) → include nel fronte → Qui · `SCENARIO-A`
- [Scenario B · Soglia di freccia più alta](../scenario/SCENARIO-B.md) → include nel fronte → Qui · `SCENARIO-B`
- [Staffa 410 · G1](LAYOUT-410.md) → ha come ultimo dominatore → Qui · `LAYOUT-410`
