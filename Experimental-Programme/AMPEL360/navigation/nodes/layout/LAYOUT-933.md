[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 933 · G1

`AMPEL360/LAYOUT-933`

A dominata · B dominata · C esclusa

### Geometria G1

`1010010111` da R01 a R10. Nervature presenti: R01, R03, R06, R08, R09, R10. Massa **160,829 g**. Indice di costo **191,412**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,47976253 | 0,07023747 | 96,98540 | 0 | — |
| B | Dominata | 0,47976253 | 0,17023747 | 96,98540 | 0 | — |
| C | Esclusa | 0,55172691 | -0,00172691 | 111,53321 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `(1,1296824037349191 ; 1,1464004915395756]`. Dominatori in A: 24. L’ultima geometria dominante è la 409. Al limite inferiore è ancora ammissibile. La candidata entra nel fronte solo oltre quel valore. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `b9b5c5cdec35610ebc0682bcaa8f8d5da273116bee25088a925ce768c383b380`
- C · `32aafa8620a48caa048d85db3571a39e2c7eb1b2b2cf7ced67fe2e1d564966ca`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 409 · G1](LAYOUT-409.md) · `LAYOUT-409`

## In ingresso

- [Staffa 921 · G1](LAYOUT-921.md) → ha come ultimo dominatore → Qui · `LAYOUT-921`
- [933 → 921 · Cambia la composizione del fronte](../review/REVIEW-921.md) → confronta → Qui · `REVIEW-921`
