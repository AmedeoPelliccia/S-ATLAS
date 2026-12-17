[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 617 · G1

`AMPEL360/LAYOUT-617`

A dominata · B dominata · C esclusa

### Geometria G1

`1001011001` da R01 a R10. Nervature presenti: R01, R04, R06, R07, R10. Massa **159,233 g**. Indice di costo **172,875**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,51023263 | 0,03976737 | 90,47458 | 0 | — |
| B | Dominata | 0,51023263 | 0,13976737 | 90,47458 | 0 | — |
| C | Esclusa | 0,58676752 | -0,03676752 | 104,04577 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `(1,0540043169250195 ; 1,0779396917899948]`. Dominatori in A: 3. L’ultima geometria dominante è la 662. Al limite inferiore è ancora ammissibile. La candidata entra nel fronte solo oltre quel valore. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `f64403e8e85129a449339496ce66b57cb1a976ebfa741a8bb67d658413954b08`
- C · `e15a2386189ccc31a1cc0bd7d3935c4637de5c4117da083c23517a76c62ecdc4`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 662 · G1](LAYOUT-662.md) · `LAYOUT-662`

## In ingresso

- [Staffa 614 · G1](LAYOUT-614.md) → ha come ultimo dominatore → Qui · `LAYOUT-614`
