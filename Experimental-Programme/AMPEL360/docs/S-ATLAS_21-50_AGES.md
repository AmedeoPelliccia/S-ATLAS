[Indice dei rapporti](REPORTS.md) · [PDF originale](S-ATLAS_21-50_AGES.pdf)

# S-ATLAS 21-50 · Staffa del pack

**AGES-21-50-001** · Cooling · QAOA, metodo classico e memoria AGES · 16 dicembre 2026 · Modello sintetico · LC-A

## 01 · Esito — Quale metodo scegliere?

Con dieci nervature opzionali si possono valutare tutte le 1.024 combinazioni. Il riferimento per decidere è quindi il fronte completo del modello, calcolato direttamente.

> **Il metodo classico resta la prima scelta.** A parità di 320 proposte, la ricottura simulata ha recuperato tutti i 19 punti di Pareto in 20 prove su 20. QAOA simulato su CPU ci è riuscito 18 volte su 20. L’enumerazione diretta fornisce anche la garanzia di completezza entro questa famiglia.

### Scenario A · Massa e costo delle 1.024 alternative

![Massa installata in grammi e indice di costo delle 1.024 alternative. I candidati 597 e 682 individuano gli estremi del fronte di Pareto.](assets/ages-21-50-pareto.png)

Il grafico distingue 917 alternative escluse, 88 ammissibili dominate e 19 sul fronte di Pareto. Per l’indice di costo è preferibile il valore più basso.

| Candidato | ID | Massa installata (g) | Indice di costo | Punta (mm) | Tensione (MPa) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Massa minima | 597 | 155,689 | 193,57 | 0,5487 | 95,4 |
| Costo minimo | 682 | 162,631 | 139,58 | 0,5332 | 90,5 |

L’indice di costo è sintetico e senza valuta. L’opzione 597 risparmia 6,94 g rispetto alla 682 e aumenta l’indice di costo di 53,99 punti. La soglia di spostamento è 0,550 mm. Il margine di appena 0,00126 mm della 597 richiede un’analisi di sensibilità.

> **Limite della conclusione.** Geometria, materiale, carichi, costi e criteri sono ipotesi di studio. Il risultato riguarda un telaio piano discreto. Mancano dati reali del pack, analisi tridimensionale, prove fisiche e qualificazione del processo ALM.

## 02 · Modello — Dieci nervature, tre carichi

Le alternative cambiano solo le diagonali. Le due estremità di sinistra sono incastrate, il nodo superiore destro riceve i carichi. Gli spessori colorati rappresentano le nervature in proiezione.

![I telai 597 e 341 hanno una diversa diagonale nell’ultima campata.](assets/ages-21-50-ribs.png)

| ID | Nervature da R01 a R10 | Esito |
| ---: | --- | --- |
| 597 | `1010101001` | Ammessa in A |
| 341 | `1010101010` | Esclusa in A, recuperata in B |

I due schemi differiscono soltanto nell’ultima campata. Il bit di sinistra indica R01. In ogni campata il primo bit seleziona la diagonale ascendente, il secondo quella discendente. Gli incroci proiettati non formano nodi comuni.

### Parametri sintetici fissati prima del confronto

| Voce | Definizione del modello |
| --- | --- |
| Nodi e ingombro | 12 nodi, 5 campate, lunghezza 161 mm, altezza da 70 a 42 mm |
| Elementi | 16 travi fisse e 10 opzionali, nodi rigidi, 30 gradi di libertà liberi |
| Materiale ideale | E = 70.000 MPa, densità = 2,7 g/cm³, comportamento lineare isotropo |
| Forze (Fx, Fy) in N | (0, −1.250) / (+560, −720) / (−420, +900), applicate separatamente |
| Soglie A | Spostamento risultante ≤ 0,55 mm e tensione nominale ≤ 140 MPa |
| Accessibilità ipotizzata | Vietate le coppie R03+R04 e R07+R08 per mantenere due varchi |
| Massa | Somma dei volumi delle travi per densità, più 60 g di fissaggi comuni |

Il calcolo usa elementi di telaio Euler–Bernoulli. Per ogni schema si risolve il sistema elastico per i tre carichi. Il controllo usa il massimo spostamento della punta e la massima tensione normale nominale alle estremità delle travi, combinando sforzo assiale e flessione.

**Che cosa rappresenta il costo?** L’indice parte da 100 e aggiunge termini per massa delle nervature, pulizia e interferenze locali. È una scelta illustrativa. I varchi sono un controllo geometrico semplificato. Supporti, orientamento, difetti, instabilità, fatica, vibrazioni e accesso reale all’ispezione restano da verificare.

## 03 · Confronto — Prestazioni a parità di proposte

Venti ripetizioni per metodo. Ogni prova genera 64 proposte per ciascuno di cinque pesi massa–costo. I duplicati contano nel rendimento. Ogni configurazione distinta viene verificata una volta per prova.

### Risultati mediani su 320 proposte

| Metodo | Ammissibili | ID distinti | Punti ritrovati sul fronte esatto | Prove con fronte 19/19 | Tempo |
| --- | ---: | ---: | ---: | ---: | ---: |
| Classico · Ricottura | 95,94% | 32 | 19 | 20 / 20 | 9,07 ms |
| QAOA · Simulatore | 80,94% | 125,5 | 19 | 18 / 20 | 95,24 ms |
| Uniforme casuale | 10,47% | 275,5 | 4 | 0 / 20 | 7,99 ms |

Le due prove QAOA incomplete hanno trovato 18 punti. Il rapporto mediano tra ipervolume recuperato e ipervolume esatto è 100% per entrambi i metodi guidati e 90,33% per il campionamento uniforme.

### Tempi sullo stesso processore

La tabella riporta in millisecondi la mediana e gli estremi dell’intervallo 25°–75° percentile indicato dal tratto scuro del grafico originale. I valori sono arrotondati a due decimali dai dati archiviati in `results/summary.json`.

| Metodo | 25° percentile (ms) | Mediana (ms) | 75° percentile (ms) |
| --- | ---: | ---: | ---: |
| Ricottura | 8,70 | 9,07 | 10,99 |
| Enumerazione | 27,56 | 29,85 | 34,96 |
| QAOA simulato | 88,49 | 95,24 | 109,48 |

L’enumerazione risolve direttamente tutti i 1.024 telai in un’unica elaborazione. La visita completa consente di verificare direttamente il fronte della famiglia discreta.

### Secondo confronto · Finestra comune di 250 ms

Si conteggiano soltanto i cicli completi di cinque pesi conclusi entro la finestra, riutilizzando i calcoli della singola prova. Tutti e tre i campionatori trovano il fronte completo in tutte le ripetizioni. Anche la ricerca uniforme riesce a visitare tutte le configurazioni nella finestra. Su questo problema il limite di tempo discrimina poco.

> **Costo computazionale e limiti del confronto.** La mediana di QAOA è circa 10,5 volte il tempo della ricottura. Il tempo include codifica, ricerca, estrazione e verifica. Le 320 proposte finali non equivalgono a pari lavoro interno. Si confrontano implementazioni su CPU. Nessun processore quantistico è stato utilizzato e manca una misura energetica calibrata.

## 04 · Verifica — Che cosa ottimizza QAOA?

Il modello quadratico QUBO assegna un punteggio economico a ogni combinazione. La verifica strutturale indipendente stabilisce se la proposta può entrare nel confronto ingegneristico.

### Funzione minimizzata per ciascun peso *w*

> *w* × massa normalizzata + (1 − *w*) × costo normalizzato + 0,45 × campate vuote + 0,60 × varchi ostruiti

Gli estremi di scala sono il telaio senza nervature e quello con tutte le nervature.

### Minimi esatti del QUBO e minimi dopo la verifica

| Peso massa | Minimo QUBO | Verifica in A | Minimo ammissibile |
| ---: | ---: | --- | ---: |
| 0,00 | 682 | Ammesso | 682 |
| 0,25 | 682 | Ammesso | 682 |
| 0,50 | 682 | Ammesso | 682 |
| 0,75 | 341 | Escluso | 342 |
| 1,00 | 341 | Escluso | 597 |

Per il minimo ammissibile si applicano gli stessi pesi a massa e costo fra le sole alternative ammissibili. Il termine sulle campate vuote approssima la rigidezza e non contiene le equazioni strutturali. Anche risolvendo il QUBO esattamente, per due pesi su cinque il minimo viola la soglia di spostamento.

### Perché si recuperano più punti dei soli minimi

La procedura verifica tutti i campioni, inclusi quelli che non minimizzano il QUBO, e conserva le proposte non dominate. I cinque minimi esatti del modello semplificato, da soli, restituiscono un solo ID ammissibile distinto. Recuperare un fronte completo e trovare il minimo del QUBO sono due obiettivi diversi.

Il simulatore usa 10 qubit ideali, profondità *p* = 2 e valori attesi calcolati sull’intero vettore di stato. Per ogni peso sceglie fra otto partenze e ottimizza quattro angoli con L-BFGS-B. La ricottura impiega 64 catene con otto passate di dieci proposte di inversione, una per ciascun bit a ogni passata.

> **Controllo di sensibilità sugli angoli.** Con un massimo di 24 iterazioni, 77 ottimizzazioni su 100 raggiungono il limite. Con il limite portato a 160, tutte e 100 convergono secondo il criterio numerico. La copertura completa rimane 18 prove su 20 e il tempo mediano sale a circa 115 ms.

## 05 · Memoria AGES — Il valore delle alternative scartate

**AGES · Artificial General Evolutive System.** L’esperimento mantiene la storia di ogni candidato. Una nuova valutazione riceve il proprio scenario e conserva il collegamento al verdetto precedente.

| Scenario | Limite | Carichi | Ammesse | Pareto | ID più leggera |
| --- | ---: | ---: | ---: | ---: | ---: |
| A · Riferimento | 0,55 mm | 100% | 107 | 19 | 597 |
| B · Criterio diverso | 0,65 mm | 100% | 108 | 20 | 341 |
| C · Nuovi carichi | 0,55 mm | 115% | 38 | 5 | 869 |

### B · Stessa fisica, nuovo criterio

La 341 arriva a 0,55579 mm. In A supera il limite di 0,00579 mm. In B diventa la più leggera, a 154,287 g. Le risposte archiviate bastano per riclassificare tutte le alternative. Un ricalcolo separato ha confermato il riuso. La soglia modificata è un’ipotesi sperimentale, senza autorizzazione a cambiare un requisito reale.

### C · Il modello deve essere risolto di nuovo

In C il carico cresce del 15% rispetto ad A. Nessuno dei 19 punti originari è ancora ammissibile. I cinque nuovi punti erano tutti dominati in A. La 869 passa da 0,47774 a 0,54940 mm. Conservare solo i precedenti vincitori avrebbe eliminato ogni nuova soluzione di Pareto.

| ID in C | Massa (g) | Indice costo | Punta (mm) |
| ---: | ---: | ---: | ---: |
| 869 | 159,318 | 203,93 | 0,54940 |
| 921 | 160,974 | 194,51 | 0,52712 |
| 918 | 161,016 | 190,03 | 0,54278 |
| 937 | 162,674 | 177,61 | 0,54753 |
| 922 | 162,861 | 176,23 | 0,53408 |

### Analisi esplorativa · Diversità dei candidati

Tra le 320 proposte generate per A, QAOA aveva già visitato in media 4,45 dei 5 futuri punti di C, la ricottura 0,10 e il caso uniforme 1,70. È una misura retrospettiva. Anche una regola classica costruita dopo l’analisi, con una diagonale per campata e al massimo una aggiuntiva, recupera i tre fronti con 80 candidati. Nessun vantaggio quantistico dimostrato.

## 06 · Architettura — Memoria laterale e fonti

Il prototipo conserva separatamente i dati del calcolo e il loro indice SQLite. Le interrogazioni automatiche producono risultati da esaminare. Nessuna scrittura raggiunge una CSDB o una baseline di prodotto.

### Come si recupera una decisione

| Oggetto | Ruolo e prova di integrità |
| --- | --- |
| Fonti dello studio | Modello, requisiti, risposte e verdetti con impronte SHA-256 |
| Memoria derivata | 1.024 schemi, 2.048 risposte fisiche e 3.072 valutazioni complessive dei tre scenari |
| Vista `trace` | Collega ID, valori, criteri, esito e righe dei file di origine |
| Vista `reactivated` | Ritrova i sei passaggi da esclusa o dominata a Pareto |
| Controllo di validità | Se cambia l’impronta delle fonti, la consultazione automatica si arresta |
| Autorità | Il responsabile tecnico valuta la proposta. Nessun rilascio automatico |

Il database è ricostruibile dai file sorgente. Sono stati provati la ricostruzione, il blocco delle scritture attraverso il lettore e il rifiuto di un record obsoleto dopo una modifica simulata al materiale. Le impronte verificano coerenza locale. Per impiego industriale servirebbero fonti autenticate e firme indipendenti.

### Controlli numerici e limiti di validità

Il test di una mensola semplice coincide con la soluzione analitica in doppia precisione entro 10⁻¹². Il fronte è stato verificato anche per confronto diretto fra coppie. Per tutti i 5.120 casi peso–configurazione sono state confrontate le forme QUBO, Ising e diretta. Il circuito a uno strato coincide con il prodotto matriciale esplicito entro 10⁻¹³.

Queste prove verificano il calcolo implementato. La massa minima in A cambia già passando da 0,550 a 0,545 mm di soglia, con la 405 al posto della 597. Occorrono proprietà reali del materiale, tolleranze e margini robusti prima di scegliere una geometria.

### Riferimenti di metodo

- Farhi, Goldstone, Gutmann · [A Quantum Approximate Optimization Algorithm](https://arxiv.org/abs/1411.4028)
- Kotil et al. · [Quantum approximate multi-objective optimization](https://doi.org/10.1038/s43588-025-00873-y)
- Applied Sciences · [Topology Optimization of an Aerospace Bracket](https://www.mdpi.com/2076-3417/13/24/13218)
- EASA · [CM-S-008, Issue 04, Additive Manufacturing](https://www.easa.europa.eu/sites/default/files/dfu/cm-s-008_issue-04_final-tracked.pdf)
