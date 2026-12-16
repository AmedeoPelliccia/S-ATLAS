[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 343 · G1

`AMPEL360/LAYOUT-343`

A dominata · B dominata · C esclusa

### Geometria G1

`1110101010` da R01 a R10. Nervature presenti: R01, R02, R03, R05, R07, R09. Massa **159,868 g**. Indice di costo **216,287**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,53093919 | 0,01906081 | 103,10399 | 0 | — |
| B | Dominata | 0,53093919 | 0,11906081 | 103,10399 | 0 | — |
| C | Esclusa | 0,61058006 | -0,06058006 | 118,56959 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 31. La 869 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `1db9ca59821c68bf94f5788515db7376bd9b82d1de9b299846f121f4a4120a6d`
- C · `88ef3a57a08770ea66836494c159bcfb2717307432bae862cee720c6fa723159`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 869 · G1](LAYOUT-869.md) · `LAYOUT-869`
