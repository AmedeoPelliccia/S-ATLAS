[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 937 · G1

`AMPEL360/LAYOUT-937`

A dominata · B dominata · C sul fronte

### Geometria G1

`1001010111` da R01 a R10. Nervature presenti: R01, R04, R06, R08, R09, R10. Massa **162,674 g**. Indice di costo **177,611**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,47611417 | 0,07388583 | 88,45862 | 0 | — |
| B | Dominata | 0,47611417 | 0,17388583 | 88,45862 | 0 | — |
| C | Sul fronte | 0,54753129 | 0,00246871 | 101,72741 | 0 | — |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `(1,1157571622283142 ; 1,15]`. Dominatori in A: 17. L’ultima geometria dominante è la 410. Al limite inferiore è ancora ammissibile. La candidata entra nel fronte solo oltre quel valore. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `fd8df0384ed8f5a617865b1dbfcac0651b58b0432e127c703bc51f7bf0137d20`
- C · `38eb355d5f1a1390d9147ff5a8fdc4cca7d7da93a7345d88db52fc7d53e51a1e`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 410 · G1](LAYOUT-410.md) · `LAYOUT-410`

## In ingresso

- [Scenario C · Carichi maggiorati del 15%](../scenario/SCENARIO-C.md) → include nel fronte → Qui · `SCENARIO-C`
- [Staffa 934 · G1](LAYOUT-934.md) → ha come ultimo dominatore → Qui · `LAYOUT-934`
