[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 601 · G1

`AMPEL360/LAYOUT-601`

A dominata · B dominata · C esclusa

### Geometria G1

`1001101001` da R01 a R10. Nervature presenti: R01, R04, R05, R07, R10. Massa **157,534 g**. Indice di costo **184,770**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,51925281 | 0,03074719 | 93,07071 | 0 | — |
| B | Dominata | 0,51925281 | 0,13074719 | 93,07071 | 0 | — |
| C | Esclusa | 0,59714073 | -0,04714073 | 107,03132 | 0 | freccia |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · Nessun intervallo. Dominatori in A: 2. La 421 resta dominante finché la candidata è ammissibile nel dominio. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `62d7fbdeaea63af65922c2b26eaaf1e3495cc40dab6c96fcacca0e4c98dfc4e4`
- C · `5e33d1cec9dff111487fe08b7269ea2d35f49dc91e5a24686746a86e2d54f190`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 421 · G1](LAYOUT-421.md) · `LAYOUT-421`
