# AGES / CLDB · Quando riaprire una decisione sulla staffa 21-50

**S-ATLAS · AMPEL360 — Aircraft Master Programme for the Engineering Lifecycle · 16 dicembre 2026**  
Studio sintetico separato dal README del progetto. [Rapporto illustrato](S-ATLAS_AGES_CLDB_21-50.md) · [Esiti del riesame](derived/activation.json) · [Intervalli per geometria](derived/windows.csv) · [Query SQL](windows.sql)

**Proposta.** Conservare per ogni giudizio le condizioni che lo giustificano e quelle che richiedono un nuovo esame. Una stessa geometria può essere competitiva staticamente, scartata per vibrazione su una serie e riesaminabile su un’altra. La cronologia deve poter ricostruire tutti e tre i giudizi.

## Come ripetere lo studio

Estrarre l’archivio in una directory nuova. Usare CPython 3.10+ con SQLite e funzioni JSON, senza l’opzione di ottimizzazione. L’esecuzione di riferimento usa CPython 3.13.2. Bastano i moduli standard. Mantenere intatti i byte degli ingressi, compresi i fine riga. I comandi si eseguono dalla cartella di questa guida.

~~~sh
python -B check_projection.py
python -B reactivate.py --previous 1 --factor 1 --previous-damping 2200 --damping 11000
python -B reactivate.py --previous 1 --factor 1.003 --damping 11000
python -B reactivate.py --previous 1.146 --factor 1.147
python -B reactivate.py --audit
python -B windows.py trial
~~~

Il primo comando interroga in sola lettura la copia originale della CLDB 0.1.0. I tre comandi successivi mostrano il riesame della 597, il suo ritiro per freccia e lo scambio fra 933 e 921. Il quinto ripete i controlli sulle vibrazioni e i casi negativi. L’ultimo ricostruisce le tabelle statiche e ricalcola tutte le geometrie in una cartella che deve ancora essere creata. A ogni nuova esecuzione scegliere un nome diverso da una cartella già presente.

Per provare il blocco fuori campo eseguire `python -B reactivate.py --factor 1.16`. Esito atteso `HOLD` con codice 2. Gli script lavorano localmente. Nessuna scrittura verso la CLDB, la gestione configurazione o la CSDB. I nomi di stato dimostrativi valgono per la sola coda di riesame. `WITHDRAW` ritira una proposta di esame nel nuovo contesto e lascia intatte le decisioni già registrate.

## 1. Quanto si può comprimere una prova?

Il dossier X21 0.1.0, pp. 1–2, confronta le combinazioni L / 597 e I / 682 su due interfacce. [comfort.py](comfort.py) riproduce il modello armonico VIB-2DOF-21-50 rev. 01. Il programma aggiunge un esperimento sullo smorzamento modale equivalente del pavimento, mantenendo fissi gli altri coefficienti. Il limite sintetico è 0,250 m/s² sulla risposta RMS al punto FLOOR-P01-Z, maggiorata del 10%, a ciascun tono intero da 45 a 75 Hz. La forza armonica resta 5 N RMS.

| Evidenza conservata per L / 597 | Prova a 6.200 N·s/m | Risposta |
| --- | --- | --- |
| Solo i toni peggiori delle due cabine note | 45 e 54 Hz, massimo 0,248635 m/s² | Falsa accettazione |
| Tutti i 31 toni | 50, 51, 52 e 53 Hz oltre limite, massimo 0,253867 m/s² | Scarto |
| Soglia derivata per il modello e il requisito bloccati | 6.200 è sotto 6.399,392896… N·s/m | Scarto, da verificare sui 31 toni |

I soli picchi dei due estremi farebbero sbagliare 26 giudizi sugli 881 valori previsti dalla griglia. Nell’intervallo di studio per ciascuna frequenza, il determinante dinamico si scrive `D(c) = D0 + c D1`. Il numeratore della risposta in accelerazione non dipende da c. Il vincolo equivale a `|D(c)|² ≥ K²`, con K calcolato dalla forza, dal tono, dalla rigidezza complessa del supporto, dal fattore 1,10 e dal limite. La routine `thresholds` controlla per ogni tono il coefficiente quadratico positivo e il coefficiente lineare non negativo. Solo allora il massimo delle 31 soglie dà una condizione necessaria e sufficiente per questa singola domanda.

Per L governa 52 Hz. L’[audit](derived/activation.json) confronta la condizione analitica con il calcolo armonico diretto in 54.684 verifiche di tono, comprese due ascisse appena ai lati della soglia di L. La bisezione numerica individua la stessa soglia a 6.399,392896 N·s/m. Cambiando eccitazione, accoppiamento, insieme dei toni, incertezza o requisito, occorre ricostruire la verifica. Nessuna conclusione sul comfort complessivo o sulle frequenze fra i toni.

## 2. Dove la 597 può essere riesaminata

Nel modello statico A la 597 ha una freccia di 0,54874236 mm. Per la famiglia di carichi proporzionali il suo fattore massimo è 1,00229185947. A 1,003 la freccia arriva a 0,55038859 mm e supera il limite anche nella cabina CUSTOM. La 682 arriva a 0,53481878 mm. Le due verifiche sono indipendenti per costruzione. Imporre a uno stesso caso il superamento di entrambe è una nuova ipotesi di studio. Non costituisce una convalida dell’installazione.

Il valore di 6,942 g del dossier X21 è la differenza di massa delle sole staffe. L’interfaccia CUSTOM si assume già presente. Non si può attribuire a questo caso un risparmio netto di massa installata, costo, energia o emissioni.

## 3. Quando riemerge una scartata

La priorità di riesame è diversa per tre casi.

| Causa | Informazione richiesta | Azione |
| --- | --- | --- |
| Vincolo violato | Margine, unità, condizione critica e revisione del requisito | Ricalcolare la risposta se cambia la fisica. Riapplicare la regola se cambia solo la soglia e i dati sono sufficienti. |
| Alternativa dominata | Popolazione, obiettivi e identità di tutti i dominatori | Rivedere il confronto anche se la risposta della candidata peggiora. |
| Prova insufficiente o obsoleta | Prova mancante, contesto e autorità | Sospendere la conclusione e richiedere la prova. |

G1 codifica dieci nervature binarie. Sia λ il fattore applicato uniformemente ai carichi statici della configurazione A, con 1 ≤ λ ≤ 1,15. Obiettivi da minimizzare sono massa e indice di costo. Il modello lineare, la popolazione e la regola di accesso restano fissi. Le 917 geometrie già inammissibili in A non possono rientrare aumentando solo il carico.

Per ciascuna delle 107 ammissibili definiamo

- **Uᵢ** come il minimo fra 0,550 mm diviso per la freccia iniziale e 140 MPa diviso per la tensione iniziale.
- **Dᵢ** come le geometrie ammissibili in A con entrambi gli obiettivi almeno altrettanto buoni e almeno uno strettamente migliore.
- **Lᵢ** come il massimo degli U fra i membri di Dᵢ, oppure zero quando Dᵢ è vuoto.

La geometria i è non dominata esattamente quando **Lᵢ < λ ≤ Uᵢ** nel dominio. A λ = Lᵢ l’ultimo dominatore è ancora ammissibile. Nei [risultati CSV](derived/windows.csv) gli estremi sono intersecati col dominio. Usare il flag `pareto_somewhere` e i flag di inclusione, poiché 67 righe rappresentano intervalli vuoti. Le fasce numeriche cautelative della dimostrazione (10⁻⁸ sul fattore e 10⁻⁵ N·s/m sulla soglia di vibrazione) generano HOLD. Non sono tolleranze industriali o stime dell’incertezza del modello.

| Confronto | Risultato osservato |
| --- | --- |
| Solo estremi, poi griglia ogni 5 punti percentuali, poi intervalli esatti | 24, 34 e 40 geometrie distinte sul fronte |
| Da +14,6% a +14,7% | Il fronte ha sempre cinque elementi. La 933 lascia il posto alla 921, che aveva 29 dominatori. |
| A +15%, confronto solo con il vecchio fronte | 38 ammissibili rimaste, 33 proposte in eccesso rispetto al fronte |
| A +15%, tutte le dominanze iniziali | 869, 918, 921, 922 e 937 |
| A +15%, distanza di Hamming ≤ 2 dai 19 layout iniziali del fronte | 455 alternative più 19 iniziali. Si perde la 921. |

La prova riguarda una metrica di somiglianza specifica. Non misura le prestazioni di una rete neurale. Il [ricalcolo diretto](oracle.py) usa lo stesso modello matematico e un’implementazione distinta dal calcolo degli intervalli. I 221 fattori sono 151 punti regolari e i 70 punti medi definiti dai 69 cambi di ammissibilità. Gli estremi sono verificati separatamente con le disuguaglianze. I risultati numerici e gli scarti massimi sono in [summary.json](derived/summary.json).

**Controesempio al riuso fuori dominio.** Nello scenario B la soglia della freccia passa da 0,550 a 0,650 mm. La 341, esclusa in A, entra nel fronte. Un indice limitato alle 107 ammissibili in A non può trovarla. Servono la popolazione completa e un nuovo confronto. Si veda [retrieval.json](derived/retrieval.json).

## 4. Integrazione con la CLDB esistente

La [query](windows.sql) usa la vista `bracket` e la tabella `dominance` nello scope 21-50/G1 e legge esclusivamente A. [check_projection.py](check_projection.py) apre la copia SQLite originale in sola lettura, ne controlla l’impronta, confronta le 3.584 coppie con quelle ricavate dagli obiettivi e ricostruisce tutti i 221 fronti. [Esito della verifica](derived/projection.json). Il CSV contiene anche B e C per i confronti a posteriori. Nessun verdetto di B o C entra nella costruzione degli intervalli.

Per una futura integrazione, risolvere i riferimenti `source_revision`, `physical_context`, `assessment_rule`, `population` e `response` dal contesto in ingresso. Calcolare una proiezione derivata dalla loro combinazione. Conservare il motivo, i testimoni della dominanza e la versione della regola. Al cambio di una dipendenza aprire un nuovo `change_event`, ripetere la verifica e presentare un’eventuale `proposal` per revisione. Nel dimostratore l’esito è solo JSON locale. Il chiamante seleziona un caso sintetico bloccato. Non è presente un connettore che rilevi cambiamenti reali.

Una nuova decisione di configurazione richiede autorità ed evidenze proprie. Una richiesta editoriale alla Common Source Data Base (CSDB) richiede inoltre applicabilità, dati strutturali e revisioni coerenti. La relazione di montaggio PART_OF e quella di carico TRANSFERS_LOAD_TO rimangono distinte. Si applica il contratto X21 0.2.0, consegnato separatamente.

## 5. Che cosa trasferire dal testo allegato

- **Memoria associativa.** La somiglianza può ordinare la ricerca. Il controllo completo delle dipendenze evita che un caso lontano, come la 921, scompaia. Le perdite di richiamo e le false accettazioni devono essere misurate separatamente.
- **QRAM e codifica in ampiezza.** La capacità di indirizzare una popolazione non garantisce di recuperare a piacere tutti i record classici. Un indice leggero rimanda a prove integre. Il vantaggio da cercare è la riduzione del lavoro necessario per una domanda ben definita.
- **Controllo condizionale.** L’analogia con il feed-forward riguarda la scelta della verifica successiva dopo un risultato. Il programma resta classico. Un modello statistico può proporre una priorità, mentre una regola riproducibile identifica i controlli dovuti.
- **Esperimento successivo.** Confrontare ricerca esaustiva, indice di dipendenze e recupero approssimato a parità di accesso ai dati. Misurare costo di costruzione, aggiornamento, latenza, memoria, energia e false esclusioni su famiglie mai usate nella costruzione. Il presente test non ha misurato un vantaggio di calcolo, QAOA, hardware quantistico o addestramento neurale.

### Riferimenti

- [J. de Kleer, An assumption-based TMS, 1986](https://doi.org/10.1016/0004-3702(86)90080-9). Le giustificazioni dipendono da insiemi di ipotesi. La regola di Pareto qui proposta è una derivazione specifica di G1.
- [V. Giovannetti, S. Lloyd, L. Maccone, Quantum random access memory](https://arxiv.org/abs/0708.1879).
- [R. Raussendorf, D. Browne, H. Briegel, Measurement-based quantum computation with cluster states](https://arxiv.org/abs/quant-ph/0301052).
- [E. Tang, A quantum-inspired classical algorithm for recommendation systems](https://arxiv.org/abs/1807.04271). Il confronto dipende dal modello di accesso e di campionamento.
- [G. Low, V. Kliuchnikov, L. Schaeffer, Trading T gates for dirty qubits in state preparation and unitary synthesis](https://arxiv.org/abs/1812.00954). I costi di preparazione e le risorse ausiliarie vanno inclusi nella valutazione.

Gli ingressi G1 provengono dal pacchetto S-ATLAS CLDB 0.1.0 e il modello armonico dal profilo X21. Gli intervalli, le simulazioni intermedie e le prove di perdita di informazione sono elaborazioni nuove. Il rapporto storico sulle otto istanze XML è conservato nel pacchetto separato X21 0.2.0.

