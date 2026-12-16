[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 683 · G1

`AMPEL360/LAYOUT-683`

A dominata · B dominata · C esclusa

### Geometria G1

`1101010101` da R01 a R10. Nervature presenti: R01, R02, R04, R06, R08, R10. Massa **166,325 g**. Indice di costo **172,485**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,51367485 | 0,03632515 | 80,19612 | 0 | — |
| B | Dominata | 0,51367485 | 0,13632515 | 80,19612 | 0 | — |
| C | Esclusa | 0,59072608 | -0,04072608 | 92,22553 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 17. La 874 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `769a3e7a3e69999ff6a504cbbc74dea76c4c0ef9416be750a8a665a85eacb6e2`
- C · `58f8113e8f94470eac16ca8aa783e696717b1fcfa3ed07ed4b5940050898d671`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 874 · G1](LAYOUT-874.md) · `LAYOUT-874`
