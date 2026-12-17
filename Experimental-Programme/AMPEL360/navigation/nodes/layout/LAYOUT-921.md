[AMPEL360 · Experimental Programme](../../README.md) · [Fonte](../../../demonstrators/cldb/reports/assessments.csv)

# Staffa 921 · G1

`AMPEL360/LAYOUT-921`

A dominata · B dominata · C sul fronte

### Geometria G1

`1001100111` da R01 a R10. Nervature presenti: R01, R04, R05, R08, R09, R10. Massa **160,974 g**. Indice di costo **194,506**.

### Risposte e giudizi

| Caso | Esito | Freccia (mm) | Margine (mm) | Tensione (MPa) | Varchi ostruiti | Vincoli violati |
| --- | --- | --- | --- | --- | --- | --- |
| A | Dominata | 0,45836353 | 0,09163647 | 90,52885 | 0 | — |
| B | Dominata | 0,45836353 | 0,19163647 | 90,52885 | 0 | — |
| C | Sul fronte | 0,52711806 | 0,02288194 | 104,10818 | 0 | — |

Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.

### Carichi proporzionali

**Fronte di Pareto** · `(1,1464004915395756 ; 1,15]`. Dominatori in A: 29. L’ultima geometria dominante è la 933. Al limite inferiore è ancora ammissibile. La candidata entra nel fronte solo oltre quel valore. L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. Gli estremi tra parentesi quadre sono inclusi.

### Impronte SHA-256 delle risposte

- A e B · `989c1e23acbb1c56ae2369d0aacf3cd4e22a4de0663c1fb1e1272c1a5461d995`
- C · `48a443a4f5eae53f8e25c09d955c89d9799c3ef35f8d261e8e1e2f2057cc001c`

## In uscita

- Qui → appartiene a → [G1 · Staffa del pack di raffreddamento](../family/FAMILY-G1.md) · `FAMILY-G1`
- Qui → ha come ultimo dominatore → [Staffa 933 · G1](LAYOUT-933.md) · `LAYOUT-933`

## In ingresso

- [Scenario C · Carichi maggiorati del 15%](../scenario/SCENARIO-C.md) → include nel fronte → Qui · `SCENARIO-C`
- [Staffa 347 · G1](LAYOUT-347.md) → ha come ultimo dominatore → Qui · `LAYOUT-347`
- [Staffa 359 · G1](LAYOUT-359.md) → ha come ultimo dominatore → Qui · `LAYOUT-359`
- [Staffa 407 · G1](LAYOUT-407.md) → ha come ultimo dominatore → Qui · `LAYOUT-407`
- [Staffa 411 · G1](LAYOUT-411.md) → ha come ultimo dominatore → Qui · `LAYOUT-411`
- [Staffa 423 · G1](LAYOUT-423.md) → ha come ultimo dominatore → Qui · `LAYOUT-423`
- [Staffa 438 · G1](LAYOUT-438.md) → ha come ultimo dominatore → Qui · `LAYOUT-438`
- [Staffa 441 · G1](LAYOUT-441.md) → ha come ultimo dominatore → Qui · `LAYOUT-441`
- [Staffa 599 · G1](LAYOUT-599.md) → ha come ultimo dominatore → Qui · `LAYOUT-599`
- [Staffa 603 · G1](LAYOUT-603.md) → ha come ultimo dominatore → Qui · `LAYOUT-603`
- [Staffa 615 · G1](LAYOUT-615.md) → ha come ultimo dominatore → Qui · `LAYOUT-615`
- [Staffa 630 · G1](LAYOUT-630.md) → ha come ultimo dominatore → Qui · `LAYOUT-630`
- [Staffa 633 · G1](LAYOUT-633.md) → ha come ultimo dominatore → Qui · `LAYOUT-633`
- [Staffa 663 · G1](LAYOUT-663.md) → ha come ultimo dominatore → Qui · `LAYOUT-663`
- [Staffa 693 · G1](LAYOUT-693.md) → ha come ultimo dominatore → Qui · `LAYOUT-693`
- [Staffa 855 · G1](LAYOUT-855.md) → ha come ultimo dominatore → Qui · `LAYOUT-855`
- [Staffa 885 · G1](LAYOUT-885.md) → ha come ultimo dominatore → Qui · `LAYOUT-885`
- [Staffa 886 · G1](LAYOUT-886.md) → ha come ultimo dominatore → Qui · `LAYOUT-886`
- [Staffa 889 · G1](LAYOUT-889.md) → ha come ultimo dominatore → Qui · `LAYOUT-889`
- [Staffa 890 · G1](LAYOUT-890.md) → ha come ultimo dominatore → Qui · `LAYOUT-890`
- [Staffa 949 · G1](LAYOUT-949.md) → ha come ultimo dominatore → Qui · `LAYOUT-949`
- [Staffa 950 · G1](LAYOUT-950.md) → ha come ultimo dominatore → Qui · `LAYOUT-950`
- [Staffa 953 · G1](LAYOUT-953.md) → ha come ultimo dominatore → Qui · `LAYOUT-953`
- [933 → 921 · Cambia la composizione del fronte](../review/REVIEW-921.md) → riesamina → Qui · `REVIEW-921`
