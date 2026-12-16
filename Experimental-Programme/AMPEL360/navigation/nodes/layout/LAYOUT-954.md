[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 954 · G1

`AMPEL360/LAYOUT-954`

A dominata · B dominata · C dominata

### Geometria G1

`0101110111` da R01 a R10. Nervature presenti: R02, R04, R05, R06, R08, R09, R10. Massa **167,366 g**. Indice di costo **188,161**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,44225881 | 0,10774119 | 90,59373 | 0 | — |
| B | Dominata | 0,44225881 | 0,20774119 | 90,59373 | 0 | — |
| C | Dominata | 0,50859763 | 0,04140237 | 104,18279 | 0 | — |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 42. La 922 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `749ba5cd11c8e89fec7960fecccca13395c490b676f7a64f14cb592cd10e2d92`
- C · `f99c247d986387015d75fa28c01d2a093c12960d93e24c42cec3a6eebdccd604`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 922 · G1](LAYOUT-922.md) · `LAYOUT-922`

## In ingresso

- [Staffa 699 · G1](LAYOUT-699.md) → ha come ultimo dominatore → Qui · `LAYOUT-699`
- [Staffa 939 · G1](LAYOUT-939.md) → ha come ultimo dominatore → Qui · `LAYOUT-939`
