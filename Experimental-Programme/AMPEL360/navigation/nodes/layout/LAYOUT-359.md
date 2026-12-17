[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 359 · G1

`AMPEL360/LAYOUT-359`

A dominata · B dominata · C esclusa

### Geometria G1

`1110011010` da R01 a R10. Nervature presenti: R01, R02, R03, R06, R07, R09. Massa **161,567 g**. Indice di costo **209,392**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,49623956 | 0,05376044 | 104,06331 | 0 | — |
| B | Dominata | 0,49623956 | 0,15376044 | 104,06331 | 0 | — |
| C | Esclusa | 0,57067549 | -0,02067549 | 119,67280 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 43. La 921 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `9cf7e8c73d032a6e3a62ca53215c5319f7fde15514390366017710b96fa0ce08`
- C · `9d4e51b9cd6ae7a4baa44b896bef057beda55eab71f4f7467cb11e63d9945552`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 921 · G1](LAYOUT-921.md) · `LAYOUT-921`
