[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 409 · G1

`AMPEL360/LAYOUT-409`

A dominata · B dominata · C esclusa

### Geometria G1

`1001100110` da R01 a R10. Nervature presenti: R01, R04, R05, R08, R09. Massa **157,643 g**. Indice di costo **185,341**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,48686250 | 0,06313750 | 96,11740 | 0 | — |
| B | Dominata | 0,48686250 | 0,16313750 | 96,11740 | 0 | — |
| C | Esclusa | 0,55989188 | -0,00989188 | 110,53501 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `(1,0814456756893756 ; 1,1296824037349191]`. Dominatori in A: 4. L’ultima geometria dominante è la 421. Al limite inferiore è ancora ammissibile. La candidata entra nel fronte solo oltre quel valore. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `6d79b0d2986776bcf38db4bdd0bfaecc04927b46de1ab9d5caba191311527542`
- C · `c2200e89aca5574e548245ff088b69b222fbc05cb204f0b6c92125a77b26d0b0`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 421 · G1](LAYOUT-421.md) · `LAYOUT-421`

## In ingresso

- [Staffa 373 · G1](LAYOUT-373.md) → ha come ultimo dominatore → Qui · `LAYOUT-373`
- [Staffa 378 · G1](LAYOUT-378.md) → ha come ultimo dominatore → Qui · `LAYOUT-378`
- [Staffa 854 · G1](LAYOUT-854.md) → ha come ultimo dominatore → Qui · `LAYOUT-854`
- [Staffa 857 · G1](LAYOUT-857.md) → ha come ultimo dominatore → Qui · `LAYOUT-857`
- [Staffa 869 · G1](LAYOUT-869.md) → ha come ultimo dominatore → Qui · `LAYOUT-869`
- [Staffa 917 · G1](LAYOUT-917.md) → ha come ultimo dominatore → Qui · `LAYOUT-917`
- [Staffa 918 · G1](LAYOUT-918.md) → ha come ultimo dominatore → Qui · `LAYOUT-918`
- [Staffa 933 · G1](LAYOUT-933.md) → ha come ultimo dominatore → Qui · `LAYOUT-933`
