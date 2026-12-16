[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 918 · G1

`AMPEL360/LAYOUT-918`

A dominata · B dominata · C sul fronte

### Geometria G1

`0110100111` da R01 a R10. Nervature presenti: R02, R03, R05, R08, R09, R10. Massa **161,016 g**. Indice di costo **190,034**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,47198239 | 0,07801761 | 85,11229 | 0 | — |
| B | Dominata | 0,47198239 | 0,17801761 | 85,11229 | 0 | — |
| C | Sul fronte | 0,54277975 | 0,00722025 | 97,87913 | 0 | — |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `(1,1296824037349191 ; 1,15]`. Dominatori in A: 24. L’ultima geometria dominante è la 409. Al limite inferiore è ancora ammissibile. La candidata entra nel fronte solo oltre quel valore. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `125ed8fcf13196add6707dada424f308b3dbb825d67a23c8e82420671270e7c7`
- C · `952e476f435dae0885855de4cdf23a33c259c1adfe2126b26f4098641f3f6d87`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 409 · G1](LAYOUT-409.md) · `LAYOUT-409`

## In ingresso

- [Scenario C · Carichi maggiorati del 15%](../scenario/SCENARIO-C.md) → include nel fronte → Qui · `SCENARIO-C`
- [Staffa 870 · G1](LAYOUT-870.md) → ha come ultimo dominatore → Qui · `LAYOUT-870`
- [Staffa 873 · G1](LAYOUT-873.md) → ha come ultimo dominatore → Qui · `LAYOUT-873`
