[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 869 · G1

`AMPEL360/LAYOUT-869`

A dominata · B dominata · C sul fronte

### Geometria G1

`1010011011` da R01 a R10. Nervature presenti: R01, R03, R06, R07, R09, R10. Massa **159,318 g**. Indice di costo **203,929**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,47773877 | 0,07226123 | 97,02007 | 0 | — |
| B | Dominata | 0,47773877 | 0,17226123 | 97,02007 | 0 | — |
| C | Sul fronte | 0,54939959 | 0,00060041 | 111,57308 | 0 | — |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `(1,1296824037349191 ; 1,15]`. Dominatori in A: 21. L’ultima geometria dominante è la 409. Al limite inferiore è ancora ammissibile. La candidata entra nel fronte solo oltre quel valore. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `3aa1cf758468220c413282825c9277ab602b13564c77bfcc5a3035545d868f3e`
- C · `bc2367b619a5b5ea4fee9ccb4c4ce954396de556ccb6cd990d3da6a4c73a5089`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 409 · G1](LAYOUT-409.md) · `LAYOUT-409`

## In ingresso

- [Scenario C · Carichi maggiorati del 15%](../scenario/SCENARIO-C.md) → include nel fronte → Qui · `SCENARIO-C`
- [Staffa 343 · G1](LAYOUT-343.md) → ha come ultimo dominatore → Qui · `LAYOUT-343`
- [Staffa 377 · G1](LAYOUT-377.md) → ha come ultimo dominatore → Qui · `LAYOUT-377`
- [Staffa 437 · G1](LAYOUT-437.md) → ha come ultimo dominatore → Qui · `LAYOUT-437`
- [Staffa 629 · G1](LAYOUT-629.md) → ha come ultimo dominatore → Qui · `LAYOUT-629`
