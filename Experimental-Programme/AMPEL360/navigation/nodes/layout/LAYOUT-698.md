[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 698 · G1

`AMPEL360/LAYOUT-698`

A dominata · B dominata · C esclusa

### Geometria G1

`0101110101` da R01 a R10. Nervature presenti: R02, R04, R05, R06, R08, R10. Massa **165,436 g**. Indice di costo **168,407**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,49252261 | 0,05747739 | 90,61078 | 0 | — |
| B | Dominata | 0,49252261 | 0,15747739 | 90,61078 | 0 | — |
| C | Esclusa | 0,56640101 | -0,01640101 | 104,20240 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 10. La 938 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `6aa2c15c00e86b5c35d7c5ef58140c50e3a92307320a3a31dc45c76ff80fb838`
- C · `c74137c59fe5ab92507058107312f2e35445002e6e39dfb21b69ffe4c5cf2a54`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 938 · G1](LAYOUT-938.md) · `LAYOUT-938`
