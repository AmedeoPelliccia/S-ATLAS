[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 630 · G1

`AMPEL360/LAYOUT-630`

A dominata · B dominata · C esclusa

### Geometria G1

`0110111001` da R01 a R10. Nervature presenti: R02, R03, R05, R06, R07, R10. Massa **162,080 g**. Indice di costo **197,225**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,48316218 | 0,06683782 | 86,70944 | 0 | — |
| B | Dominata | 0,48316218 | 0,16683782 | 86,70944 | 0 | — |
| C | Esclusa | 0,55563651 | -0,00563651 | 99,71585 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 36. La 921 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `bf8b914d57148df0a7ee3a611aa53bb08801a83aba42a6354d74ac823e8795d7`
- C · `8849f0ab7fe8a7b30e025da032b5fb5bf62147835ba77bb98b126272495d6040`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 921 · G1](LAYOUT-921.md) · `LAYOUT-921`
