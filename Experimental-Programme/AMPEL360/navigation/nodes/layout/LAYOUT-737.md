[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 737 · G1

`AMPEL360/LAYOUT-737`

A esclusa · B esclusa · C esclusa

### Geometria G1

`1000011101` da R01 a R10. Nervature presenti: R01, R06, R07, R08, R10. Massa **157,987 g**. Indice di costo **171,565**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Esclusa | 0,82123648 | -0,27123648 | 243,95667 | 1 | freccia, tensione, accesso |
| B | Esclusa | 0,82123648 | -0,17123648 | 243,95667 | 1 | freccia, tensione, accesso |
| C | Esclusa | 0,94442195 | -0,39442195 | 280,55017 | 1 | freccia, tensione, accesso |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

Esclusa già in A. A vincoli invariati, aumentare i carichi proporzionalmente non può renderla ammissibile. La soglia diversa di B richiede un confronto separato.

### Impronte SHA-256 delle risposte

- A e B · `c2337ab0d6109d01c1e11ad3c8d44621544b18e599afc5802c22eea8398c8c50`
- C · `3a803cac30b544536a94a14f89205b8e63dec48cbc70c2109c7c195712a26fc1`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
