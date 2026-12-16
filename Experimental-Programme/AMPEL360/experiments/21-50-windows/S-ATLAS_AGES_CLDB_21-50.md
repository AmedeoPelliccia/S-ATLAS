# Quando una staffa torna in gioco

**S-ATLAS · AGES e CLDB · AMPEL360 · SNS 21-50 · Studio sintetico del 16 dicembre 2026**

[Indice dei rapporti](../../docs/REPORTS.md) · [PDF originale](S-ATLAS_AGES_CLDB_21-50.pdf) · [Ripetere lo studio](README.md) · [Risultati](derived/activation.json)

La proposta L / 597 supera il limite di vibrazione nella cabina STD e lo rispetta nella CUSTOM. Quali dati deve ricordare AGES per valutare una terza cabina senza dare un falso via libera?

## 1. Il picco si sposta al cambiare dello smorzamento

Nel modello X21 la frequenza peggiore è 54 Hz per STD e 45 Hz per CUSTOM. Portiamo lo smorzamento equivalente del pavimento a **6.200 N·s/m**. Entrambe le frequenze passano la verifica, ma quattro delle altre la falliscono.

![Accelerazione RMS maggiorata del 10%. Le frequenze di 45 e 54 Hz rispettano il limite di 0,250 m/s². Da 50 a 53 Hz il limite viene superato.](assets/frequenze.png)

Il grafico mostra il tratto da 45 a 56 Hz dei 31 toni valutati. I cerchi vuoti identificano i due picchi storici. Il massimo si sposta a **52 Hz**.

| Controllo a 6.200 N·s/m | Massimo (m/s²) | Toni oltre soglia | Esito |
| --- | ---: | ---: | --- |
| Solo 45 e 54 Hz | 0,248635 | 0 su 2 | Falsa accettazione |
| Tutti i toni da 45 a 75 Hz | 0,253867 | 4 su 31 | Scarto corretto |

Sugli 881 valori di smorzamento da 2.200 a 11.000 N·s/m, a passi di 10, il controllo ridotto accetterebbe per errore **26 casi consecutivi**, da 6.140 a 6.390. Il conteggio dipende dalla griglia scelta e non stima la probabilità di errore in servizio.

> **Regola proposta per la Common Latent Database**  
> Conservare il collegamento alla risposta completa e alla regola che l’ha valutata. Per accelerare una domanda specifica si può calcolare una soglia derivata. Se la domanda cambia, AGES deve poter ricostruire il confronto dai dati originali.

Il [rapporto X21 0.1.0](../../demonstrators/x21/S-ATLAS_X21_v0.1.0.md) documenta i due casi di partenza. Il modello `VIB-2DOF-21-50` rev. 01 e il requisito `REQ-COMF-21-50-001` rev. 01 si trovano in [comfort.py](comfort.py). Il caso intermedio è una nuova simulazione. La soglia di 0,250 m/s² è dimostrativa.

## 2. Due condizioni per riaprire la 597

La vibrazione dipende qui dall’interfaccia di cabina. La freccia dipende dai carichi statici. Un solo esito «accettata» confonderebbe due verifiche distinte e due motivi per riaprire la decisione.

![Campo di riesame per la staffa 597. La zona favorevole richiede smorzamento di almeno 6.399,39 N·s/m circa e aumento di carico al massimo dello 0,229% circa.](assets/condizioni.png)

| Caso simulato | Picco (m/s²) | Freccia (mm) | L / 597 |
| --- | ---: | ---: | --- |
| 1 · STD, carico iniziale | 0,388123 | 0,548742 | Scarto per vibrazione |
| 2 · CUSTOM, carico iniziale | 0,201951 | 0,548742 | Riesame possibile |
| 3 · CUSTOM, +0,3% | 0,201951 | 0,550389 | Scarto per freccia |

La soglia di smorzamento calcolata sui 31 toni è circa **6.399,39 N·s/m**. La determina il tono a 52 Hz. Il limite di freccia di 0,550 mm lascia alla 597 un aumento di carico di appena lo 0,2292%. Al +0,3% la 682 rimane sotto il limite con 0,534819 mm e supera anche la verifica di vibrazione.

> **Un cambio di stato può riguardare una sola verifica.** Nel caso 3 AGES ritira la proposta di riesame per la 597 e conserva il risultato favorevole di vibrazione nel suo contesto. La nuova causa di scarto è la freccia. La decisione storica per la serie CUSTOM resta ricostruibile.

I carichi statici sono scalati uniformemente e la forza armonica resta fissa a 5 N RMS. L’interfaccia varia solo per smorzamento. I due modelli sono indipendenti per costruzione. Queste soglie non sono valori di progetto.

## 3. Rientrare senza migliorare

Una staffa può peggiorare e diventare comunque competitiva. Per trovarla, AGES deve ricordare quali alternative la superavano in massa e costo e quando ciascuna smette di essere ammissibile.

### I due estremi nascondono 16 configurazioni

Delle 1.024 geometrie, 107 soddisfano i vincoli iniziali. Aumentando il carico fino al 15%, 40 compaiono almeno una volta sul fronte di Pareto. Ne troviamo 19 all’inizio, 5 alla fine e **16 soltanto fra i due estremi**.

![Intervalli di Pareto per sei geometrie. Alla 597 succede la 405. Alla 421 succedono, nell’ordine, 409, 933 e 921.](assets/intervalli.png)

Un cerchio vuoto esclude l’estremo. Fino a quel punto è ancora ammissibile l’ultima alternativa dominante. La [tabella degli intervalli](derived/windows.csv) riporta i limiti e le alternative che impedivano l’ingresso.

### Scambio fra 933 e 921 a parità di numero di soluzioni

| Carico | Freccia 933 (mm) | Freccia 921 (mm) | Pareto · 5 soluzioni |
| --- | ---: | ---: | --- |
| +14,6% | 0,549808 | 0,525285 | 933 presente, 921 esclusa |
| +14,7% | 0,550288 | 0,525743 | 921 al posto della 933 |

Anche la freccia della 921 aumenta. A +14,7% la 933 oltrepassa il limite di 0,550 mm. Era l’ultima delle 29 alternative che dominavano la 921. Cambiano le identità nel fronte, mentre la sua dimensione resta cinque.

Al +15% nessuna delle 19 soluzioni iniziali è ancora ammissibile. Ricordare solo i confronti con quelle 19 lascia 38 candidate. Le **3.584 relazioni iniziali** tra le 107 ammissibili permettono di ritrovare le 5 non dominate.

La verifica comprende 226.304 ricalcoli statici su 151 punti regolari e 70 punti intermedi. La [query SQL](windows.sql) sulla CLDB 0.1.0 in sola lettura restituisce gli stessi [221 fronti](derived/sweep.csv). I [risultati della verifica](derived/projection.json) documentano il confronto numerico. Non sono state eseguite prove fisiche.

## 4. Che cosa deve ricordare AGES

Per ogni conclusione, registrare le prove che la sostengono, le ipotesi da cui dipende e il cambiamento che richiederebbe una nuova verifica. La CLDB può così proporre un riesame mirato.

| Elemento | Informazioni richieste |
| --- | --- |
| Prova di origine | Identificare fonte responsabile, revisione, unità e impronta. Collegare tutti i 31 toni, la geometria e il requisito alle rispettive versioni. |
| Motivo dello scarto | Distinguere limite violato, perdita nel confronto tra alternative e dato mancante. Per la 921 registrare anche l’identità della 933. |
| Regola di riesame | Conservare il dominio di validità e i valori di soglia con estremi inclusi o esclusi. Una nuova geometria o una nuova regola invalidano l’indice. |
| Evento e autorità | Registrare la variazione, la prova da ripetere e le occorrenze coinvolte. AGES propone il riesame. La decisione resta di competenza della funzione autorizzata. |

### Tre spunti dal calcolo quantistico

- **Accesso per indirizzo.** Il parallelo con la QRAM riguarda la selezione. L’indice risolve un riferimento alla prova completa. Non si presume di comprimere 1.024 fascicoli in dieci qubit.
- **Controllo condizionale.** Dal feed-forward si può riprendere la dipendenza fra esito e passo successivo. Il cambio di interfaccia attiva la verifica di vibrazione. Un cambio di carico attiva quella statica.
- **Confronto classico.** Prima di valutare un acceleratore, misurare anche preparazione, aggiornamento e verifica. In questo caso una ricerca entro due bit dalle 19 geometrie iniziali esamina 455 alternative e perde la 921.

### Dal riesame alla pubblicazione

Una verifica favorevole non determina la frase del Data Module. Nel [contratto X21](../../demonstrators/x21/CONTRACT.md), la NHA si può citare come destinataria dei carichi solo se PLM e analisi strutturale identificano la stessa occorrenza. Per CUSTOM il carico va alla traversa del pavimento.

### Riferimenti e limiti

L’analogia riguarda l’architettura. L’esperimento usa calcolo classico deterministico. Nessuna prova su QPU e nessuna misura di vantaggio quantistico. Per le giustificazioni condizionali il riferimento diretto è il lavoro di de Kleer.

- J. de Kleer (1986), [An assumption-based TMS](https://doi.org/10.1016/0004-3702(86)90080-9), *Artificial Intelligence* 28, 127–162.
- V. Giovannetti, S. Lloyd, L. Maccone, [Quantum random access memory](https://arxiv.org/abs/0708.1879).
- R. Raussendorf, D. Browne, H. Briegel, [Measurement-based quantum computation with cluster states](https://arxiv.org/abs/quant-ph/0301052).
- E. Tang, [A quantum-inspired classical algorithm for recommendation systems](https://arxiv.org/abs/1807.04271).
