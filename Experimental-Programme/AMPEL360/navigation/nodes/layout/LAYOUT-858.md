[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 858 · G1

`AMPEL360/LAYOUT-858`

A dominata · B dominata · C esclusa

### Geometria G1

`0101101011` da R01 a R10. Nervature presenti: R02, R04, R05, R07, R09, R10. Massa **161,350 g**. Indice di costo **183,751**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,48924286 | 0,06075714 | 92,48787 | 0 | — |
| B | Dominata | 0,48924286 | 0,16075714 | 92,48787 | 0 | — |
| C | Esclusa | 0,56262929 | -0,01262929 | 106,36105 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `(1,1157571622283142 ; 1,1241860600251792]`. Dominatori in A: 22. L’ultima geometria dominante è la 410. Al limite inferiore è ancora ammissibile. La candidata entra nel fronte solo oltre quel valore. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `658b9822a62b1edf058db96338d4cd7df830d9ad052c1e6cce12617bf52f68de`
- C · `04e18a069d95e167b88c50ed242621a683995ba635a6912e85adcefd1f637871`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 410 · G1](LAYOUT-410.md) · `LAYOUT-410`
