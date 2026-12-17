[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 857 · G1

`AMPEL360/LAYOUT-857`

A dominata · B dominata · C esclusa

### Geometria G1

`1001101011` da R01 a R10. Nervature presenti: R01, R04, R05, R07, R09, R10. Massa **159,463 g**. Indice di costo **202,024**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,48301343 | 0,06698657 | 90,38750 | 0 | — |
| B | Dominata | 0,48301343 | 0,16698657 | 90,38750 | 0 | — |
| C | Esclusa | 0,55546545 | -0,00546545 | 103,94562 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `(1,1296824037349191 ; 1,1386846917844329]`. Dominatori in A: 23. L’ultima geometria dominante è la 409. Al limite inferiore è ancora ammissibile. La candidata entra nel fronte solo oltre quel valore. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `b806bde7e4e5c34632047294678c4b52f9ee6cef97a3ce29e8ab6ee404f9fdd7`
- C · `2973feeac1038019fad681d1bf4c82d27cdf12365ecc45673d8a923f3f227f02`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 409 · G1](LAYOUT-409.md) · `LAYOUT-409`

## In ingresso

- [Staffa 374 · G1](LAYOUT-374.md) → ha come ultimo dominatore → Qui · `LAYOUT-374`
