[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 603 · G1

`AMPEL360/LAYOUT-603`

A dominata · B dominata · C esclusa

### Geometria G1

`1101101001` da R01 a R10. Nervature presenti: R01, R02, R04, R05, R07, R10. Massa **163,115 g**. Indice di costo **199,398**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,50657283 | 0,04342717 | 92,85398 | 0 | — |
| B | Dominata | 0,50657283 | 0,14342717 | 92,85398 | 0 | — |
| C | Esclusa | 0,58255876 | -0,03255876 | 106,78208 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 49. La 921 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `cf4086bf423b6477e4967cd8997164a9234cc9c816eef4edc1b6f08901ba5314`
- C · `1bf1724a4305afa15d37edbb3ac8a70dc1e0b200219bdfe1ab4fa79f4015e5dd`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 921 · G1](LAYOUT-921.md) · `LAYOUT-921`
