[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 874 · G1

`AMPEL360/LAYOUT-874`

A dominata · B dominata · C esclusa

### Geometria G1

`0101011011` da R01 a R10. Nervature presenti: R02, R04, R06, R07, R09, R10. Massa **163,049 g**. Indice di costo **171,855**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,48051247 | 0,06948753 | 90,08074 | 0 | — |
| B | Dominata | 0,48051247 | 0,16948753 | 90,08074 | 0 | — |
| C | Esclusa | 0,55258934 | -0,00258934 | 103,59285 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `(1,1157571622283142 ; 1,1446112963684436]`. Dominatori in A: 13. L’ultima geometria dominante è la 410. Al limite inferiore è ancora ammissibile. La candidata entra nel fronte solo oltre quel valore. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `bec79ac5ef7747364e517e6e874f365949489919617242258170c121e28d12c8`
- C · `aad597238dd7ef4a4cc433efc24622903b2ba719a571c7caaef929907839c034`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 410 · G1](LAYOUT-410.md) · `LAYOUT-410`

## In ingresso

- [Staffa 683 · G1](LAYOUT-683.md) → ha come ultimo dominatore → Qui · `LAYOUT-683`
