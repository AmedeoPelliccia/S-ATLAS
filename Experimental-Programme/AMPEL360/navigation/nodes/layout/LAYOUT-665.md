[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 665 · G1

`AMPEL360/LAYOUT-665`

A dominata · B dominata · C esclusa

### Geometria G1

`1001100101` da R01 a R10. Nervature presenti: R01, R04, R05, R08, R10. Massa **159,045 g**. Indice di costo **174,752**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,50813269 | 0,04186731 | 90,51439 | 0 | — |
| B | Dominata | 0,50813269 | 0,14186731 | 90,51439 | 0 | — |
| C | Esclusa | 0,58435259 | -0,03435259 | 104,09155 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `(1,0371401983446873 ; 1,082394452071229]`. Dominatori in A: 2. L’ultima geometria dominante è la 677. Al limite inferiore è ancora ammissibile. La candidata entra nel fronte solo oltre quel valore. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `5b704282719a8aa8d458a0d66a61e663166a799783f4c991de1ffcacff294875`
- C · `0c6ae5607c17d8bbf2295bc868d02a05f3efd6904fbe0ef65bd723233796f090`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 677 · G1](LAYOUT-677.md) · `LAYOUT-677`
