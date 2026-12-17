[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 614 · G1

`AMPEL360/LAYOUT-614`

A dominata · B dominata · C esclusa

### Geometria G1

`0110011001` da R01 a R10. Nervature presenti: R02, R03, R06, R07, R10. Massa **159,275 g**. Indice di costo **173,402**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,49965223 | 0,05034777 | 88,84931 | 0 | — |
| B | Dominata | 0,49965223 | 0,15034777 | 88,84931 | 0 | — |
| C | Esclusa | 0,57460006 | -0,02460006 | 102,17670 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `(1,0779396917899948 ; 1,1007656307805875]`. Dominatori in A: 4. L’ultima geometria dominante è la 617. Al limite inferiore è ancora ammissibile. La candidata entra nel fronte solo oltre quel valore. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `11c8d5ba7b66643edd8fb673d83b2b7071f516841a390278381b73b7707ed18a`
- C · `e36ac2d9fd20f7dfb73a38605433b17887271ea19590104877ecd67c676aab14`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 617 · G1](LAYOUT-617.md) · `LAYOUT-617`
