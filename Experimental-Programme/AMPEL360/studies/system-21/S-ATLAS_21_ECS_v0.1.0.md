# S-ATLAS · System 21 — Environmental control

**S-ATLAS-ECS-021 / v0.1.0 / 16 dicembre 2026 / Proposta LC-A**

[Indice dei rapporti](../../docs/REPORTS.md) · [PDF originale](S-ATLAS_21_ECS_v0.1.0.pdf)

## 21   Environmental control

**Dai requisiti alla pianificazione delle pubblicazioni tecniche**

Il primo caso da provare è il raffreddamento del pack. Se il punto di prova cambia, chi esamina la capacità dichiarata deve poter risalire al modello, all’allestimento provato e alle voci editoriali da riesaminare. Un valore in kW, da solo, non basta.

**Decisione proposta  /  iniziare dal 21-50**  
Usare il punto di funzionamento come identificatore comune. Mantenere aperta la scelta del ciclo e verificare la propagazione verso 21-90. Usare 21-20 come controllo indipendente solo finché portata e interfacce di distribuzione restano invariate.

### Indice delle dieci schede SNS

| SNS | Perimetro della Table 4 | Oggetto della prova | Pagina PDF |
| --- | --- | --- | --- |
| [21-00](#21-00--general) | General | Governo della configurazione | 05 |
| [21-10](#21-10--compression) | Compression | Dal compressore alla mappa di prova | 06 |
| [21-20](#21-20--distribution) | Distribution | Identità di rami e installazioni | 07 |
| [21-30](#21-30--pressurization-control) | Pressurization control | Pressione cabina e versione del controllo | 08 |
| [21-40](#21-40--heating) | Heating | Calore utile e sorgente energetica | 09 |
| [21-50](#21-50--cooling) | Cooling | Prestazione del pack al punto di progetto | 10 |
| [21-60](#21-60--temperature-control) | Temperature control | Dalla zona al canale di misura | 11 |
| [21-70](#21-70--moistureair-contaminant-control) | Moisture/air contaminant control | Qualità dell’aria e manutenzione | 12 |
| [21-80](#21-80--liquidgas-coolant) | Liquid/gas coolant | Circuito di servizio per apparati | 13 |
| [21-90](#21-90--integrated-environmental-control-system-ecs) | Integrated Environmental Control System (ECS) | Evidenza della funzione integrata | 14 |

Le righe dell’indice aprono le schede nel PDF. Metodo e confini alle pp. 2–4. Caso integrato, indice P0 e risultati alle pp. 15–17. Fonti e limiti alle pp. 18–19.

**Stato dell’analisi  /  70 passaggi da verificare**  
Ogni scheda espone sette rischi di perdita del significato e una prova prioritaria. I controlli già eseguiti usano dati sintetici. Nessuna anomalia è attribuita a un prodotto, a uno standard o a un fornitore senza evidenza di scambio.

## Un albero di prodotto, più viste

**Che cosa conservare ora e quali collegamenti predisporre per le fasi successive**

L’SNS classifica la funzione. La PBS identifica la parte e la sua posizione. La stessa unità può contribuire a più funzioni. L’associazione tra SNS e oggetti di programma va quindi gestita come relazione molti-a-molti, con un responsabile per ogni dato autorevole.

### Ambienti proposti per la configurazione di base

| Dominio | LC-A  /  sorgente da governare | Interfaccia futura da provare |
| --- | --- | --- |
| Requisiti | Record versionati in Git, ID stabili di requisito, funzione e caso. KNOT per la decisione, KNU per studi ed evidenze. | RM e MBSE. Scambio ReqIF, elementi SysML v2 e accesso API se supportato. |
| Definizione | PBS esistente e CAD sorgente. FreeCAD o generatore CadQuery con parametri, dichiarando quale si modifica. | PDM/PLM. Esportazione STEP, confronto di occorrenze, attributi e viste dopo reimportazione. |
| Calcolo | Python o Modelica, manifest degli input e dipendenze. Separare script di analisi e codice installato a bordo. | CAE, gestione delle simulazioni e co-simulazione. Qualificare i collegamenti per versione. |
| Produzione | Esempi sintetici di posizione, operazione, seriale, lotto e deviazione. Nessuna MBOM autonoma in LC-A. | Distinta produttiva derivata, MES e gestione qualità. Collegare l’as-built alla definizione. |
| V&V e conformità | Registro dei criteri, casi, esecuzioni ed evidenze. Stato aperto quando manca un input o una giustificazione. | Banco o HIL, gestione prove e dossier di conformità. Identificare l’articolo as-tested. |
| Supporto | Vista TPuBS riferita alla PBS, indice DMRL preliminare e piano figure. Una voce editoriale può servire più task. | LSA e CSDB. Applicabilità, dati XML, controlli XSD e BREX, validazione tecnica e IETP. |

### Perimetro eWTW

Si adotta come ipotesi la proposta LC-A del 14 dicembre 2026. Una configurazione attiva e una versione di riferimento per programma. Git conserva la storia. Gli ID sintetici del dossier non creano parti, varianti cliente o baseline aggiuntive.

**Criterio di applicabilità**  
Registrare per ciascuna funzione lo stato proposta, allocata, condivisa, esclusa con motivazione o da decidere. Per una funzione esclusa conservare decisione e criterio di riapertura. Le tecnologie e gli ambienti elencati sono candidati.

## Sette passaggi da controllare

**Come leggere i codici R, D, C, P, V, Q e L nelle dieci schede**

Le righe sono punti di controllo. V&V e conformità si pianificano già con il requisito. Produzione e certificazione usano evidenze distinte e possono avanzare in parallelo. Ogni scheda aggiunge ai riferimenti comuni quelli propri della funzione.

| ID | Percorso | Contratto minimo di scambio | Riferimenti |
| --- | --- | --- | --- |
| R | RM → MBSE | Requisito, funzione, scenario, unità, criterio e responsabile. Confrontare gli attributi prima e dopo l’importazione. | ReqIF • SysML v2 · B01 · B04 · B05 |
| D | MBSE → CAD / PDM | Legare la funzione a occorrenza, porte e revisione. Confrontare struttura, posizione e attributi nel derivato. | AP242 • ICD locale · B05 · B06 |
| C | Modello → risultati | Archiviare input, solver, dipendenze, codice e condizioni. Ripetere l’esecuzione, confrontare entro tolleranza motivata. | AP243 • FMI se utile · B07 · B08 · B14 |
| P | PDM → MES / qualità | Derivare l’operazione dalla definizione rilasciata. Legare posizione, seriale o lotto, esito ed eventuale deviazione. | AP242 • QIF • AP239 · A09 · B06 · B09 · B10 |
| V | Requisito → prova | Validare il requisito con l’utilizzatore. Per la verifica legare caso, articolo, strumenti, dati ed esito al criterio. | ARP217D • DO-160¹ · A11 · B01 · B02 |
| Q | Prova → dossier | Registrare disposizione, metodo, evidenza, configurazione, scostamenti e stato del riesame di conformità. | CS-25 • Part 21 · A01 · A05 · A07 · A08 |
| L | LSA → pubblicazioni | Collegare funzione, task, risorse, applicabilità, riga DMRL e figura. Prevedere anche la risalita a ritroso. | S-Series • S1000D · A07 · A08 · B11 · B12 |

¹ DO-160 riguarda prove ambientali di apparati. Le prove del sistema ECS installato hanno obiettivi propri. Per il software e l’hardware elettronico di bordo, valutare DO-178C e DO-254 in funzione del perimetro di assurance. Nessun livello è assegnato qui.

### Identità da far viaggiare insieme al dato

Il record di scambio conserva ID e revisione della sorgente, tipo di relazione, ID di destinazione, configurazione, condizione operativa, significato fisico, unità, tolleranza, origine del criterio, responsabile e stato. Per un risultato si aggiungono esecuzione e impronte degli input.

**Regola di modifica**  
Confrontare i record prima e dopo l’importazione. Se manca un campo essenziale, sospendere l’uso a valle. Se cambia una sorgente, aprire il riesame delle sole dipendenze dimostrate. La decisione di rilascio resta al ruolo competente.

## Confini tra funzioni condivise

**Una relazione funzionale aggiuntiva non richiede una nuova parte**

| Interfaccia | Criterio di allocazione proposto | Controllo sulla PBS |
| --- | --- | --- |
| 21-00 / 90 | La vista generale possiede l’indice comune. L’integrazione possiede requisiti emergenti, modi e prove di più sottosistemi. | Nessun duplicato di parti o manuali per la sola presenza di viste diverse. |
| 21-10 / 30 | La sorgente fornisce aria. Il controllo cabina governa pressione, valvole e indicazioni pertinenti. | Separare la mappa compressore dal profilo cabina e collegarli mediante stazione e scenario. |
| 21-20 / 30 / 60 | Classificare le valvole secondo la funzione controllata. Per attuazione condivisa, conservare più legami alla stessa occorrenza. | Verificare funzione primaria, autorità di comando e rinvii incrociati. |
| 21-20 / 80 / 90 | Aria distribuita ai rack, servizio di refrigerante e capacità integrata sono tre viste possibili della stessa utenza. | Un solo ID per il rack. Porte e servizi distinti. Esplicitare l’interfaccia col proprietario dell’apparato. |
| 21-40 / 50 / 60 | Riscaldamento e raffreddamento comprendono i comandi locali. La regolazione di zona coordina gli attuatori. | Un pack condiviso ha una definizione fisica. Collegare anche le funzioni che non generano una parte. |
| 21-50 / 70 | La condensazione può contribuire al trattamento dell’aria. Identificare separatamente il requisito di rimozione dell’umidità. | Separatore e scarico si contano una volta. Riconciliare bilancio energetico e di acqua. |
| 21-80 / altre reti | Attribuire il servizio secondo utenza e confine contrattuale, compresi eventuali scambi con sistemi esterni all’ECS. | Non estendere il circuito alle reti di propulsione senza un’interfaccia approvata. |

### Cosa resta da decidere

L’estratto fornito della Table 4 governa titoli e perimetro. Guarnizioni, disappannamento, anti-g, guide d’onda e trattamenti speciali restano nel catalogo SNS. Per il dimostratore civile la loro presenza va motivata caso per caso. Il solo codice di sistema non stabilisce l’installazione.

**Regola di tracciabilità**  
Registrare l’alias del programma separatamente dal codice SNS. Il riferimento locale 021-510 serve per trovare l’e-pack. DMC, InfoCode, ICC e identificativi delle illustrazioni richiedono una decisione distinta sulle regole applicabili.

## 21-00 · General

**Governo della configurazione**

Raccoglie i requisiti comuni, l’architettura e le interfacce ECS. La vista generale rimanda alle parti nei rispettivi sottosistemi. Non possiede un secondo albero fisico.

**Riferimenti specifici   /   A05  A07  A10  B01  B06  B07**  
CS 25.1301, .1309, .1529 e App. H • ARP85G, ARP4754B, ARP4761A • AP242 per struttura e revisioni, AP243 per le decisioni.

| ID e fase | Ambiente e informazione trasferita | Gap ipotizzato e controllo proposto |
| --- | --- | --- |
| G00-R · Requisiti | RM / SysML · Profilo operativo, occupanti e modi → requisiti assegnati ai singoli servizi ECS. | Un cambio profilo lascia vincoli orfani. Cercare requisiti senza funzione o responsabile. |
| G00-D · Disegno | PBS / CAD · Interfacce di installazione → occorrenze, zone, porte e distinta derivata. | Un P/N conta più posizioni. Confrontare ID di occorrenza e percorsi oltre alle quantità. |
| G00-C · Calcolo | Git / Python · Bilanci di massa, energia e portata → risultati per lo stesso punto di missione. | Sommare picchi non simultanei falsa il bilancio. Allineare modo, tempo e revisione. |
| G00-P · Produzione | PDM / MES · Revisione del progetto → ordine simulato, distinta derivata e installato. | Una deviazione resta fuori indice. Esigere collegamento dell’eccezione alla posizione. |
| G00-V · V&V | V&V / registro · Matrice requisito–prova → copertura delle interfacce e configurazione provata. | Il rapporto è di una revisione precedente. Riaprire le verifiche dipendenti. |
| G00-Q · Conformità | CM / conformità · Elenco delle evidenze → dossier di configurazione e indice preliminare ICA. | Riferimenti circolari simulano copertura. Risalire al dato originale e alla sua firma. |
| G00-L · Supporto | LSA / DMRL · Architettura → descrizione generale, indice e tavola funzionale ECS. | Un cambio locale invalida tutto il capitolo. Calcolare dipendenze e verificare un DM estraneo. |

**T00   /   G00-P    •    Configuration manager**  
Sostituire la revisione del pack in un solo record di installazione. Segnalare la divergenza e mantenere validi i legami non interessati.  Evidenza attesa — Elenco delle occorrenze e differenze rispetto alla baseline.

Attributi da conservare  /  funzione, occorrenza PBS, revisione, deviazione, contenuto dipendente.

P0-00   /   Descrizione generale ECS   •   Schema delle funzioni e dei confini. Architettura e interfacce riesaminate.

## 21-10 · Compression

**Dal compressore alla mappa di prova**

Comprende compressore, controlli locali, indicazioni e cablaggi associati. Il comando della pressione di cabina appartiene a 21-30. Nell’ipotesi bleedless si considera la sorgente di aria compressa elettrica.

**Riferimenti specifici   /   A02  A03  A06  A10  A11  B07**  
CS 25.831(a), contributo a .841 e .843 • valutare .1436 e .1438 per sorgente e tratto • ARP85G e ARP217D • AP243 per mappa e condizioni di calcolo.

| ID e fase | Ambiente e informazione trasferita | Gap ipotizzato e controllo proposto |
| --- | --- | --- |
| G10-R · Requisiti | RM / SysML · Fabbisogno di aria esterna → portata e pressione alla stazione dichiarata. | La richiesta di cabina diventa portata di macchina senza perdite. Verificare il bilancio con 21-20. |
| G10-D · Disegno | CAD / ICD · Bocche, attacchi, azionamento e sensori → porte e punti di misura numerati. | Una stazione si sposta nel CAD. Controllare corrispondenza tra porte, sensori e schema. |
| G10-C · Calcolo | Python / mappe · Mappa e condizioni totali di riferimento → portata, rapporto di pressione e potenza. | Portata reale e corretta condividono kg/s. Conservare definizione, formula e riferimenti. |
| G10-P · Produzione | MES / banco · P/N compressore, seriale e elettronica → configurazione montata e verbale di accettazione. | La curva appartiene a un altro allestimento. Verificare revisione mappa e abbinamento motore. |
| G10-V · V&V | V&V / banco · Dati grezzi, strumenti e incertezza → confronto con la mappa al punto prescritto. | Interpolazione oltre dominio. Segnalare i punti esterni e motivare ogni estrapolazione. |
| G10-Q · Conformità | CM / conformità · Rapporto sorgente → contributo a ventilazione e pressurizzazione installate. | Il collaudo unitario viene esteso alla cabina. Richiedere dimostrazione di sistema separata. |
| G10-L · Supporto | LSA / DMRL · Gruppo e anomalie → descrizione, ricerca guasti e prova funzionale candidata. | Un limite di banco appare in servizio. Richiedere fonte manutentiva e stazione applicabile. |

**T10   /   G10-C    •    Responsabile compressione**  
Scambiare portata corretta e reale senza cambiare l’unità. Respingere il confronto finché manca una conversione documentata.  Evidenza attesa — Mappa identificata, definizione della portata e rapporto di confronto.

Attributi da conservare  /  stazione, tipo portata, unità, condizioni totali, versione mappa, seriale.

P0-10   /   Compressore e controlli locali   •   Stazioni e connessioni del gruppo. Mappa identificata e confine con 21-30.

## 21-20 · Distribution

**Identità di rami e installazioni**

Induzione, condotte, prese, soffianti, valvole di distribuzione e raffreddamento locale dei rack ad aria. Include le funzioni accessorie della Table 4 se presenti. Valvole di regolazione pressione e temperatura vanno in 21-30 e 21-60.

**Riferimenti specifici   /   A02  A05  A10  A11  A13  B06  B09**  
CS 25.831(a), .1301 e .1309 • ARP85G, ARP217D e ARP987B se pertinente ai rack • AP242 per occorrenze, QIF per controlli dimensionali.

| ID e fase | Ambiente e informazione trasferita | Gap ipotizzato e controllo proposto |
| --- | --- | --- |
| G20-R · Requisiti | RM / modello rete · Occupazione per zona → quota di aria fresca per occupante e flusso ai rack. | Il ricircolo viene sommato all’aria fresca. Conservare origine e frazione di ogni flusso. |
| G20-D · Disegno | FreeCAD / ICD · Rami, porte, giunti e posizioni → distinta per occorrenza e vista instradamento. | Due rami con uguale P/N vengono fusi. Confrontare porte e lato dell’installazione. |
| G20-C · Calcolo | Rete 1D / CFD · Geometria, resistenze e perdite → portate per uscita e condizioni ai rack. | La mesh usa un condotto superato. Registrare impronta della geometria e ID dei bordi. |
| G20-P · Produzione | MES / metrologia · Montaggio per posizione → rilievo dimensionale, orientamento e tenuta del ramo. | La distinta è corretta ma i lati sono invertiti. Confrontare porte attese e rilevate. |
| G20-V · V&V | V&V / portate · Misure di zona → bilancio locale e totale, inclusi modi degradati applicabili. | Il totale nasconde una zona insufficiente. Verificare ogni zona al profilo assegnato. |
| G20-Q · Conformità | CM / conformità · Rapporto di ventilazione → evidenza per le condizioni di occupazione dichiarate. | Si omette l’equipaggio. Riconciliare occupanti, condizioni e campioni con il piano. |
| G20-L · Supporto | LSA / DMRL · Ramo installato → accesso, rimozione e rimontaggio, figura ricambi proposta. | Il richiamo grafico punta alla parte gemella. Risolvere figura e posizione fino alla stessa porta. |

**T20   /   G20-P    •    Responsabile distribuzione aria**  
Invertire destra e sinistra per due occorrenze dello stesso P/N. Rilevare la porta errata anche se il conteggio parti resta invariato.  Evidenza attesa — Confronto fra rete, distinta per posizione e indice dei richiami grafici.

Attributi da conservare  /  ramo, lato, porta, posizione, P/N, richiamo grafico, zona servita.

P0-20   /   Distribuzione aria per zona   •   Condotte, porte e richiami per posizione. Occorrenze distinte e geometria univoca.

## 21-30 · Pressurization control

**Pressione cabina e versione del controllo**

Regolazione della pressione in fusoliera, valvole di controllo e sovrapressione, rilevazione, indicazione e cablaggi. Interfacce verso sorgente 21-10, involucro della fusoliera e funzioni di allerta.

**Riferimenti specifici   /   A03  A05  A11  A12  B02  B03**  
CS 25.841 e .843, interfaccia strutturale .365, .1309 • ARP1270C e ARP217D • DO-178C e DO-254 da valutare sugli elementi di bordo interessati.

| ID e fase | Ambiente e informazione trasferita | Gap ipotizzato e controllo proposto |
| --- | --- | --- |
| G30-R · Requisiti | RM / SysML · Profili di volo e condizioni di guasto → requisiti di pressione, differenziale e transitori. | Il profilo nominale copre anche il guasto per errore. Tracciare scenari e criteri separati. |
| G30-D · Disegno | CAD / software · Porte di riferimento, valvole, sensori e legge di controllo → schema e parametri. | Il modello usa una presa diversa. Vincolare indirizzo logico, porta fisica e riferimento. |
| G30-C · Calcolo | Modelica / Git · Volume, perdite e legge → storia temporale delle pressioni e degli stati discreti. | Una pressione assoluta viene letta come differenziale. Dichiarare tipo, segno e riferimento. |
| G30-P · Produzione | MES / carico SW · Seriali delle unità → versione eseguibile, parametri caricati e tarature. | L’hash del sorgente viene usato come prova del carico. Confrontare immagine e configurazione. |
| G30-V · V&V | HIL / V&V · Configurazione di prova e trasduttori → risultati per scenario e confronto installato. | Il banco usa una taratura superata. Verificare strumenti, validità e sincronizzazione. |
| G30-Q · Conformità | CM / conformità · Prove di cabina e analisi di supporto → matrice .841/.843 con articoli e limitazioni. | Un test del controllore sostituisce le prove di cabina. Distinguere oggetto e livello di verifica. |
| G30-L · Supporto | LSA / DMRL · Funzioni e segnalazioni → descrizione, verifica e isolamento guasti candidati. | Un messaggio si riferisce ad altra release. Legare la tabella guasti alla versione caricata. |

**T30   /   G30-V    •    Responsabile pressurizzazione**  
Etichettare una misura differenziale come assoluta nella stessa unità. Bloccare la correlazione con il risultato atteso.  Evidenza attesa — Tracciato del canale, configurazione HW/SW e scheda del trasduttore.

Attributi da conservare  /  sensore, pressione di riferimento, segno, taratura, SW e parametri.

P0-30   /   Controllo della pressione cabina   •   Circuito delle prese e delle valvole. Riferimenti di pressione e configurazione SW.

## 21-40 · Heating

**Calore utile e sorgente energetica**

Generazione e fornitura di aria riscaldata, comandi e indicazioni propri del riscaldatore. L’anello di temperatura aria è in 21-60. Una funzione condivisa con il pack può essere assegnata senza introdurre un riscaldatore dedicato.

**Riferimenti specifici   /   A02  A04  A05  A10  A11  B02**  
CS 25.831 e .1309 • .833 e .859 solo nell’ipotesi a combustione • ARP85G e ARP217D • AP243 per bilanci e ipotesi, DO-160 per eventuali apparati.

| ID e fase | Ambiente e informazione trasferita | Gap ipotizzato e controllo proposto |
| --- | --- | --- |
| G40-R · Requisiti | RM / SysML · Condizioni fredde, dispersioni e tempi richiesti → fabbisogno termico per modo. | La sorgente viene scelta nel requisito. Registrare la prestazione separatamente dalla soluzione. |
| G40-D · Disegno | CAD / ICD · Sorgente, superfici e connessioni → occorrenza esistente o gruppo dedicato. | Una funzione integrata genera un P/N fittizio. Verificare l’allocazione fisica con 21-50. |
| G40-C · Calcolo | Python / termica · Potenza disponibile, rendimenti e perdite → calore utile trasferito all’aria. | kW elettrici e kW termici sono confusi. Verificare il tipo di potenza e il confine del bilancio. |
| G40-P · Produzione | MES / collaudo · Configurazione scelta → installazione, identificazione delle protezioni e accettazione. | Il piano di controllo presuppone un’altra sorgente. Applicarlo solo alla tecnologia scelta. |
| G40-V · V&V | V&V / banco · Misure di energia, portata e temperatura → prestazione del riscaldatore e transitori. | Il confronto usa una portata diversa. Allineare condizioni iniziali, durata e punti di misura. |
| G40-Q · Conformità | CM / conformità · Analisi dei modi di guasto → evidenza su surriscaldamento e condizioni applicabili. | Una esclusione resta priva di motivazione. Documentare la scelta e riaprirla se cambia sorgente. |
| G40-L · Supporto | LSA / DMRL · Sorgente e accessibilità → descrizione e ispezioni candidate del gruppo reale. | Una procedura per combustione entra nella vista elettrica. Filtrare i contenuti per tecnologia. |

**T40   /   G40-C    •    Responsabile riscaldamento**  
In un caso elettrico, sostituire il calore utile con l’assorbimento in kW. Rilevare la grandezza errata a parità di numero e unità.  Evidenza attesa — Bilancio con confini dichiarati e decisione sulla sorgente.

Attributi da conservare  /  sorgente, energia in ingresso, calore utile, periodo, modo operativo.

P0-40   /   Fornitura di calore   •   Percorso dell’energia verso l’aria. Sorgente allocata o funzione integrata motivata.

## 21-50 · Cooling

**Prestazione del pack al punto di progetto**

Gruppo di condizionamento, raffreddamento, comandi locali e indicazioni di apparato. Il controllo della temperatura di zona resta in 21-60. L’alias di lavoro 021-510 identifica il pack nel contesto eWTW e non estende l’SNS.

**Riferimenti specifici   /   A02  A04  A05  A10  A11  B07  B08**  
CS 25.831 e .1309, .863 solo per rischi da fluidi infiammabili • ARP85G e ARP217D • AP243 per studi alternativi, FMI per modelli scambiabili.

| ID e fase | Ambiente e informazione trasferita | Gap ipotizzato e controllo proposto |
| --- | --- | --- |
| G50-R · Requisiti | RM / SysML · Carichi sensibili e latenti, profilo e aria esterna → capacità richiesta al punto CP. | Una potenza totale sostituisce la sensibile. Specificare tipo, lato del bilancio e unità. |
| G50-D · Disegno | FreeCAD / ICD · Interfacce di aria, energia e scarico termico → ingombri, porte e stazioni del pack. | Una soluzione preliminare diventa parte definitiva. Separare interfacce comuni da opzioni. |
| G50-C · Calcolo | Python / Modelica · Stato termoigrometrico, portata e modello → capacità, consumi e calore da smaltire. | Il punto perde la base di umidità. Congelare condizioni, dominio e versione delle proprietà. |
| G50-P · Produzione | MES / banco · Configurazione pack → seriale simulato, allestimento, deviazioni e punto di accettazione. | Il rapporto è di altro allestimento. Collegare configurazione effettiva e codice della prova. |
| G50-V · V&V | V&V / dati prova · Misure alle stazioni e incertezza → confronto con la previsione per lo stesso punto. | Un valore plausibile chiude il caso sbagliato. Verificare CP e condizioni prima del margine. |
| G50-Q · Conformità | CM / conformità · Confronto modello–banco e prova integrata → evidenza di contributo al controllo termico. | Un risultato locale chiude l’intera ventilazione. Mantenere aperta la verifica di installazione. |
| G50-L · Supporto | LSA / DMRL · Confine del pack e accessi → descrizione, illustrazione e verifica funzionale pianificate. | Una task di ciclo viene anticipata. Vincolarla alla decisione tecnica e alla fonte manutentiva. |

**T50   /   G50-V    •    Responsabile pack ECS**  
Spostare il rapporto da CP-A a CP-B mantenendo lo stesso valore di capacità. Il requisito al punto A deve restare aperto.  Evidenza attesa — Scheda del punto, esecuzione ripetibile e matrice delle dipendenze P0.

Attributi da conservare  /  stazioni, punto CP, umidità, capacità totale o sensibile, allestimento.

P0-50   /   Pack di condizionamento   •   Stazioni e scambi energetici del pack. Confini comuni ora, dettagli dopo KNOT-EWTW-ECS-001.

## 21-60 · Temperature control

**Dalla zona al canale di misura**

Anello di controllo della temperatura aria con sensori, valvole di regolazione, selettori, indicazioni e cablaggi. I controlli interni che assicurano il funzionamento del riscaldatore o del cooler rimangono in 21-40 o 21-50.

**Riferimenti specifici   /   A02  A05  A10  A11  B02  B03**  
CS 25.831(e) e (f) secondo compartimenti ed eccezioni, .1309 • ARP85G, ARP217D • DO-178C, DO-254 e DO-160 ove pertinenti.

| ID e fase | Ambiente e informazione trasferita | Gap ipotizzato e controllo proposto |
| --- | --- | --- |
| G60-R · Requisiti | RM / MBSE · Zone occupate, modi e condizioni → requisiti di regolazione e disponibilità dei comandi. | Un valore medio nasconde più zone. Allocare un criterio a ogni compartimento pertinente. |
| G60-D · Disegno | ECAD / ICD · Sensore e valvola per zona → connettore, pin, canale logico e attuatore. | Il nome del segnale cambia in esportazione. Verificare la catena zona–pin–canale. |
| G60-C · Calcolo | Git / simulatore · Legge, ritardi e parametri → risposta prevista, errore e stabilità nelle condizioni definite. | Una tabella di taratura resta fuori versione. Congelare codice, valori e unità nell’esecuzione. |
| G60-P · Produzione | MES / cablaggi · Sensori montati e carico → seriali, tarature, prova di continuità e configurazione. | Due sensori uguali sono scambiati. Riconciliare la posizione con il canale acquisito. |
| G60-V · V&V | HIL / V&V · Stimolo di zona → lettura, comando, risposta e indicazione correlate nel tempo. | Il loop è stabile sulla zona errata. Confrontare anche il canale che deve restare inattivo. |
| G60-Q · Conformità | CM / conformità · Evidenze di regolazione e guasti → copertura delle zone e dei modi applicabili. | Un solo caso viene esteso a tutte le zone. Motivare equivalenze e conservare le eccezioni. |
| G60-L · Supporto | LSA / DMRL · Codice anomalia e posizione → ricerca guasti, identificazione e prova di zona. | I riferimenti di cablaggio sono obsoleti. Risolvere segnale, schema e posizione insieme. |

**T60   /   G60-D    •    Responsabile regolazione**  
Scambiare due canali di sensori con lo stesso P/N. Rilevare il disallineamento anche con temperature plausibili.  Evidenza attesa — Mappa di connessione e tracciato dello stimolo per zona.

Attributi da conservare  /  zona, canale, pin, posizione, seriale, calibrazione, versione della logica.

P0-60   /   Regolazione per zona   •   Mappa sensori, segnali e valvole. Tabella zona–canale validata sul modello.

## 21-70 · Moisture/air contaminant control

**Qualità dell’aria e manutenzione**

Controllo di umidità, ozono e contaminanti e trattamento dell’aria. Nel pilota civile si mappano le funzioni pertinenti. La presenza di filtrazioni speciali nella Table 4 non implica la loro installazione sul velivolo.

**Riferimenti specifici   /   A02  A10  A11  A13  A14  B11**  
CS 25.831(b,c) e .832 rispetto al profilo operativo • ARP85G, ARP217D, AIR4766 e ARP987B per condensa avionica • S4000P per la manutenzione preventiva.

| ID e fase | Ambiente e informazione trasferita | Gap ipotizzato e controllo proposto |
| --- | --- | --- |
| G70-R · Requisiti | RM / condizioni · Specie o proprietà, zona, quota e tempo → criterio con base di misura esplicita. | Media e valore istantaneo sono scambiati. Distinguere finestra, riferimento e metodo. |
| G70-D · Disegno | CAD / PDM · Filtro o separatore, direzione e drenaggio → posizioni e accessibilità. | Un separatore già nel pack viene duplicato. Riusare l’occorrenza e collegare le due funzioni. |
| G70-C · Calcolo | Python / curve · Portata, umidità e stato filtro → perdita di carico e impatto sul ramo 21-20. | La curva del filtro nuovo vale per ogni stato. Conservare condizione, prova e dominio. |
| G70-P · Produzione | MES / qualità · P/N, lotto, posizione e orientamento → registrazione dell’installazione. | Un ricambio compatibile per forma è dato per equivalente. Verificare specifica e funzione. |
| G70-V · V&V | V&V / laboratorio · Campioni, tarature e condizioni → rapporto per proprietà e finestra temporale. | Campioni non confrontabili vengono aggregati. Bloccare riferimenti o periodi incompatibili. |
| G70-Q · Conformità | CM / conformità · Profilo e risultati → giustificazione su aria e ozono con limitazioni dichiarate. | Si deduce l’obbligo di un dispositivo dalla voce SNS. Documentare verifica e soluzione scelta. |
| G70-L · Supporto | LSA / S4000P · Dati di degrado e analisi preventive → task, motivazione, ricambi e intervallo se approvato. | Il collaudo iniziale diventa scadenza. Esigere una fonte di manutenzione autorizzata. |

**T70   /   G70-L    •    Responsabile qualità aria**  
Sostituire la fonte dell’intervallo con il solo collaudo di produzione. Sospendere la proposta di scadenza e conservare la descrizione.  Evidenza attesa — Rinvio alla decisione manutentiva e registro delle voci sospese.

Attributi da conservare  /  proprietà misurata, finestra, stato filtro, lotto, fonte dell’intervallo.

P0-70   /   Trattamento dell’aria   •   Posizione e orientamento dell’elemento. Funzione selezionata e fonte dei criteri in servizio.

## 21-80 · Liquid/gas coolant

**Circuito di servizio per apparati**

Fornitura di refrigerante liquido o gassoso all’impianto di raffreddamento apparati, se allocata. Distinguere il servizio all’utenza dalla distribuzione aria dei rack e dal fluido interno al pack. Nessuna estensione automatica alla propulsione.

**Riferimenti specifici   /   A04  A05  A14  B06  B07**  
CS 25.1301 e .1309, .863 se il rischio è pertinente • AIR1811A solo per liquidi • AP242 per circuiti e connessioni, AP243 per bilanci e condizioni.

| ID e fase | Ambiente e informazione trasferita | Gap ipotizzato e controllo proposto |
| --- | --- | --- |
| G80-R · Requisiti | RM / ICD · Carico e limiti all’interfaccia dell’utenza → richiesta per circuito e modo. | Si attribuisce a 21-80 ogni rete termica. Identificare utilizzatore e titolarità del servizio. |
| G80-D · Disegno | CAD / materiali · Specifica fluido, connessioni, compatibilità e percorso → distinta di circuito. | Un fluido omonimo è dato per equivalente. Richiedere specifica, revisione e campo d’uso. |
| G80-C · Calcolo | Rete / Python · Proprietà del fluido e carichi → portata, scambio termico e perdite di pressione. | Il modello usa proprietà di altra miscela. Vincolare libreria e stato fisico alla specifica. |
| G80-P · Produzione | MES / tracciatura · Circuito identificato → lotto, carica se prevista, configurazione e verbale di tenuta. | Un lotto valido è attribuito alla linea sbagliata. Confrontare ID circuito e punto di servizio. |
| G80-V · V&V | V&V / banco · Misure di tenuta e prestazione → risultati all’interfaccia del carico. | La sola tenuta chiude anche la prestazione. Tenere separati i criteri e i rapporti. |
| G80-Q · Conformità | CM / conformità · Perdite e dipendenze comuni → analisi degli effetti sulle utenze interessate. | Un’analisi locale ignora utenze condivise. Ricostruire il grafo dei carichi e le esclusioni. |
| G80-L · Supporto | LSA / DMRL · Specifica applicabile e punti accessibili → identificazione e servizio candidato. | Una sostituzione di fluido si propaga ad altri circuiti. Limitare l’impatto ai legami espliciti. |

**T80   /   G80-P    •    Responsabile reti di raffreddamento**  
Nel caso liquido, associare un lotto corretto al circuito sbagliato. Rifiutare l’associazione e circoscrivere il riesame al ramo interessato.  Evidenza attesa — Registro circuito–utenza–lotto e confronto tra progetto e installato.

Attributi da conservare  /  circuito, utenza, fluido, revisione della specifica, lotto e porta di servizio.

P0-80   /   Servizio refrigerante agli apparati   •   Confini di rete e utenze. Solo se allocato, altrimenti motivare l’esclusione.

## 21-90 · Integrated Environmental Control System (ECS)

**Evidenza della funzione integrata**

Funzioni coordinate di condizionamento, raffreddamento degli apparati, riscaldamento, pressurizzazione e ventilazione di emergenza se allocate. Richiama le occorrenze esistenti. La voce 21-00 descrive la vista generale.

**Riferimenti specifici   /   A02  A03  A05  A10  A11  B01  B08  B11**  
CS 25.831, .841 e .843 per funzioni pertinenti, .1309 • ARP85G, ARP217D, ARP4754B e ARP4761A • FMI per co-simulazione, S3000L per scenari di supporto.

| ID e fase | Ambiente e informazione trasferita | Gap ipotizzato e controllo proposto |
| --- | --- | --- |
| G90-R · Requisiti | RM / SysML · Stati e transizioni → matrice dei servizi richiesti con pack indisponibile e alimentazione definita. | I requisiti locali non assegnano l’esito combinato. Definire un criterio per scenario. |
| G90-D · Disegno | MBSE / ICD · Controllori, utenze, rete elettrica e rack → dipendenze e responsabilità d’interfaccia. | Un rack compare in tre viste. Verificare che ogni ruolo rimandi allo stesso oggetto fisico. |
| G90-C · Calcolo | FMI / simulatore · Modelli accoppiati e condizioni iniziali → traiettorie e sequenza degli eventi. | I modelli disallineano gli orologi. Registrare passo, eventi e regole di sincronizzazione. |
| G90-P · Produzione | MES / integrazione · Configurazione delle unità → indice di compatibilità con versioni HW, SW e parametri. | L’insieme di unità accettate è incompatibile. Confrontare la combinazione con la definizione. |
| G90-V · V&V | HIL / V&V · Scenario degradato → prova integrata con tempi, servizi residui, allarmi e recupero. | Il rapporto è relativo a un altro carico SW. Rifiutare l’equivalenza non giustificata. |
| G90-Q · Conformità | CM / conformità · Analisi di sicurezza, prove ed eccezioni → dimostrazione per scenario e rischio residuo. | Prove isolate sostituiscono quella integrata. Richiedere il legame al caso di sistema. |
| G90-L · Supporto | LSA / DMRL · Eventi e dipendenze → descrizione integrata e isolamento guasti tra sottosistemi. | Una singola anomalia produce istruzioni contraddittorie. Designare un contenuto primario e rinvii. |

**T90   /   G90-V    •    Responsabile integrazione ECS**  
Usare un rapporto integrato relativo a un’altra immagine SW. Lasciare aperto lo scenario anche se i collaudi unitari sono positivi.  Evidenza attesa — Indice della configurazione provata e rapporto di integrazione per modo.

Attributi da conservare  /  scenario, modo, servizi richiesti, orologio, configurazione HW/SW, esito.

P0-90   /   Funzionamento coordinato ECS   •   Modi, scambi e dipendenze comuni. Architettura integrata allocata e scenari identificati.

## 21-50   Dal requisito alla voce P0

**Esempio sintetico di riesame per un cambio del punto di prova**

Si supponga di voler dimostrare la capacità frigorifera totale alle stazioni dichiarate del pack. Il requisito rimane aperto fino alla definizione del valore, delle condizioni, delle tolleranze e della regola di accettazione. Qui si prova soltanto l’identità del punto.

### Scheda minima del punto CP-A

| Gruppo di dati | Dati da vincolare nella futura prova fisica |
| --- | --- |
| Requisito e criterio | ID e revisione, modo, regime, capacità totale o sensibile, unità, tolleranza, incertezza ammissibile e fonte del criterio. |
| Stazioni e aria | Identità di ingresso e uscita, pressione e temperatura con rispettiva definizione, umidità e base di portata. Dichiarare se riferita ad aria secca o umida. |
| Scambio energetico | Bilancio adottato, trattamento della condensa, condizioni del dissipatore e potenza assorbita. Esplicitare confini e ipotesi prima di confrontare i risultati. |
| Configurazione | Modello, revisione, solver, proprietà, dati di ingresso, allestimento provato, strumenti e tarature. Identificare la tecnologia solo se selezionata. |

### Se cambia CP-A, quali oggetti tornano in riesame?

| Nodo | Dipende da | Azione prevista nel caso dimostrativo |
| --- | --- | --- |
| RUN-50 | CP-A | Ripetere il calcolo e registrare input, versione ed esito. |
| EV-50 | RUN-50 | Rivalutare se il rapporto copre il nuovo punto e il criterio. |
| INT-90 | EV-50 | Riesaminare lo scenario che utilizza la prestazione del pack. |
| P0-50 / P0-90 | EV-50 / INT-90 | Riesaminare descrizioni e figure dipendenti, senza rilascio. |
| P0-20 | Indipendente¹ | Mantenere invariata la voce solo nel grafo di prova. |

Nel campione, CP-A indica soltanto l’identità del punto. Il controllo fisico richiederà anche il confronto degli attributi e delle unità della scheda, persino quando l’identificativo rimane invariato.

¹ Se cambiano anche portata, condizioni alle porte o geometria della rete, aggiungere il legame con 21-20 e ripetere l’analisi. Un grafo incompleto produce falsi negativi.

**Decisione aperta   /   KNOT-EWTW-ECS-001**  
Usare lo stesso contratto esterno per confrontare ciclo ad aria, a vapore o combinato. Conservare gli studi come evidenze distinte. Il dossier non seleziona il ciclo e non crea una configurazione fisica per ogni alternativa.

## Indice editoriale preliminare P0

**Dieci proposte DMRL con illustrazioni e condizioni di apertura**

Ogni voce rappresenta un bisogno informativo. Una singola voce potrà generare più Data Module, oppure convergere con un’altra. I codici P0 sono chiavi locali. La numerazione DMC e ICN resta da definire con le business rules di progetto.

| ID | Contenuto candidato | Figura da pianificare | Prerequisito o vincolo |
| --- | --- | --- | --- |
| P0-00 | Descrizione generale ECS | Schema delle funzioni e dei confini | Architettura e interfacce riesaminate |
| P0-10 | Compressore e controlli locali | Stazioni e connessioni del gruppo | Mappa identificata e confine con 21-30 |
| P0-20 | Distribuzione aria per zona | Condotte, porte e richiami per posizione | Occorrenze distinte e geometria univoca |
| P0-30 | Controllo della pressione cabina | Circuito delle prese e delle valvole | Riferimenti di pressione e configurazione SW |
| P0-40 | Fornitura di calore | Percorso dell’energia verso l’aria | Sorgente allocata o funzione integrata motivata |
| P0-50 | Pack di condizionamento | Stazioni e scambi energetici del pack | Confini comuni ora, dettagli dopo KNOT-EWTW-ECS-001 |
| P0-60 | Regolazione per zona | Mappa sensori, segnali e valvole | Tabella zona–canale validata sul modello |
| P0-70 | Trattamento dell’aria | Posizione e orientamento dell’elemento | Funzione selezionata e fonte dei criteri in servizio |
| P0-80 | Servizio refrigerante agli apparati | Confini di rete e utenze | Solo se allocato, altrimenti motivare l’esclusione |
| P0-90 | Funzionamento coordinato ECS | Modi, scambi e dipendenze comuni | Architettura integrata allocata e scenari identificati |

### Dalla funzione al contenuto pubblicabile

Per la descrizione, legare funzione e interfaccia alla fonte di progetto. Per una procedura aggiungere il task analizzato, le risorse e i criteri autorizzati. Per i ricambi associare posizione, P/N ed eventuali sostituzioni approvate. Una figura deve identificare le occorrenze corrette.

**Controllo prima della redazione**  
Verificare origine e stato di ogni valore. I limiti di progetto, i limiti di collaudo di produzione e le soglie in servizio hanno finalità diverse. Una modifica avvia il riesame delle voci interessate. L’eventuale rilascio richiede le approvazioni previste.

## Esito dei controlli sintetici

**Eseguiti con validate.py sui record di esempio inclusi nel pacchetto**

Il validatore confronta SNS, baseline, oggetto e un campo discriminante per scheda. Per ogni caso verifica un record coerente, uno con campo alterato e uno con campo assente. I valori sono simboli di prova locali e non identificano hardware o dati di volo reali.

| ID | Campo confrontato | Valore atteso | Valore respinto | Esito¹ |
| --- | --- | --- | --- | --- |
| T00 | design_rev | R2 | R1 | 3 / 3 |
| T10 | flow_basis | corrected | actual | 3 / 3 |
| T20 | outlet_id | ZONE-L | ZONE-R | 3 / 3 |
| T30 | pressure_kind | differential | absolute | 3 / 3 |
| T40 | power_role | heat_to_air | electric_input | 3 / 3 |
| T50 | condition_id | CP-A | CP-B | 3 / 3 |
| T60 | channel_id | TEMP-Z1 | TEMP-Z2 | 3 / 3 |
| T70 | interval_basis | approved_maintenance | factory_test | 3 / 3 |
| T80 | circuit_id | EQ-A | EQ-B | 3 / 3 |
| T90 | software_image | BUILD-2 | BUILD-1 | 3 / 3 |

¹ Tutti e 30 i confronti hanno dato l’esito previsto. Il caso aggiuntivo di propagazione raggiunge cinque nodi dipendenti e lascia invariato il controllo P0-20. I controlli non verificano la completezza del grafo reale, la fisica dell’ECS o la validità dei criteri.

### Primo esperimento con strumenti reali

1. Il responsabile del pack identifica una KNU con il punto documentato e il requisito sorgente. Il responsabile V&V registra il criterio e prepara un rapporto di prova simulato, distinto dalla previsione.

2. Esportare dal modello e reimportare nell’ambiente ricevente. Variare solo il riferimento CP. Conservare file iniziali e finali, versioni degli strumenti, log e differenze. Ripetere lo scambio con una condizione fisica diversa a ID invariato.

3. Il responsabile pubblicazioni confronta le voci P0 attese con quelle segnalate. Chiudere il gap solo se il caso valido passa, i casi alterati sono rilevati e ogni impatto o esclusione è spiegabile. Registrare eventuali falsi positivi e negativi.

**Stato dei 70 passaggi**  
Tutti da verificare su scambio reale. Classificare ogni esito come preservato, perdita riprodotta, non conclusivo o non applicabile con motivazione. Separare limiti della norma, del profilo, dello strumento, dei dati e del processo.

## Requisiti e riferimenti ECS

**A  /  Aeronavigabilità e criteri tecnici**

I paragrafi EASA sono una selezione per lo studio civile CS-25. I testi Easy Access di lavoro e la pagina dell’emendamento 28 non costituiscono una base concordata. Controllare edizioni, applicabilità e mezzi di rispondenza prima di ogni uso formale.

**A01 · EASA • CS-25 Amendment 28** — Riferimento di confronto. Identificare emendamento applicabile, eventuali condizioni speciali e mezzi di rispondenza. [Fonte 1](https://www.easa.europa.eu/en/document-library/certification-specifications/cs-25-amendment-28)

**A02 · EASA • CS 25.831, .832, .833** — Testo di lavoro Easy Access, gennaio 2023. Ventilazione, qualità dell’aria, ozono e riscaldatori a combustione. [Fonte 1](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-large-aeroplanes-cs-25?page=28)

**A03 · EASA • CS 25.841 e .843** — Cabina pressurizzata e prove. Per i carichi sull’involucro vedere anche 25.365, pagina web 16. [Fonte 1](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-large-aeroplanes-cs-25?page=29) · [Fonte 2](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-large-aeroplanes-cs-25?page=16)

**A04 · EASA • CS 25.859 e .863** — Protezione antincendio dei riscaldatori a combustione e rischi da fluidi infiammabili, secondo installazione. [Fonte 1](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-large-aeroplanes-cs-25?page=30)

**A05 · EASA • CS 25.1301 e .1309** — Funzione, installazione e sicurezza dei sistemi. Le revisioni dei metodi accettabili vanno concordate. [Fonte 1](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-large-aeroplanes-cs-25?page=41)

**A06 · EASA • CS 25.1436 e .1438** — Esaminare sorgente e regime pneumatico per singolo tratto. Rileggere la materia sulla base di certificazione scelta. [Fonte 1](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-large-aeroplanes-cs-25?page=46)

**A07 · EASA • CS 25.1529 e Appendix H** — Istruzioni per il mantenimento dell’aeronavigabilità (ICA). Verificare anche la pertinenza dei requisiti sul cablaggio. [Fonte 1](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-large-aeroplanes-cs-25?page=68)

**A08 · EASA • Part 21, 21.A.20, .31, .33** — Dimostrazione, definizione di tipo e articolo di prova. Easy Access, luglio 2024. Vedere anche 21.A.7 per le ICA. [Fonte 1](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-initial-airworthiness-and?page=9) · [Fonte 2](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-initial-airworthiness-and?page=8)

**A09 · EASA • Part 21, 21.A.165** — Obblighi del titolare dell’approvazione di produzione, se pertinente. Distinguere la conformità di produzione dal test di sviluppo. [Fonte 1](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-initial-airworthiness-and?page=13)

**A10 · SAE ARP85G • ECS per velivoli subsonici** — Criteri di progetto e condizioni ambientali. Comprende più cicli di raffreddamento e il trattamento dell’aria. [Fonte 1](https://doi.org/10.4271/ARP85G)

**A11 · SAE ARP217D • Prove ECS installato** — Criteri di prova a terra e in volo. Usare per pianificare la verifica di sistema oltre al collaudo di unità. [Fonte 1](https://doi.org/10.4271/ARP217D)

**A12 · SAE ARP1270C • Pressurizzazione** — Prestazione e verifica del controllo di pressione cabina. Riferimento specialistico per 21-30. [Fonte 1](https://doi.org/10.4271/ARP1270C)

**A13 · SAE ARP987B • Umidità e avionica** — Condensa e umidità nel raffreddamento avionico. Rinvio tra 21-20, 21-70 e funzione integrata. [Fonte 1](https://doi.org/10.4271/ARP987B)

**A14 · SAE AIR1811A / AIR4766 • Rapporti informativi** — Rispettivamente raffreddamento a liquido e qualità percepita dell’aria. Nessun criterio di accettazione importato. [Fonte 1](https://doi.org/10.4271/AIR1811A) · [Fonte 2](https://doi.org/10.4271/AIR4766)

Le SAE ARP sono raccomandazioni tecniche. Gli AIR forniscono informazioni di contesto. La selezione delle prove e i criteri di accettazione restano di competenza del programma.

## Standard e dati di scambio

**B  /  Sviluppo, modelli, produzione e supporto**

Le schede pubbliche confermano lo scopo dei riferimenti. La mappa dei campi, le edizioni di programma e le regole di scambio sono ancora da concordare. Il registro non attesta un audit integrale delle norme a pagamento.

**B01 · SAE ARP4754B / ARP4761A** — Sviluppo di velivoli e sistemi, analisi di sicurezza. Edizioni proposte per lo studio. Accettabilità da verificare. [Fonte 1](https://doi.org/10.4271/ARP4754B) · [Fonte 2](https://doi.org/10.4271/ARP4761A)

**B02 · RTCA DO-160 / DO-178C** — Condizioni ambientali degli apparati e assurance software di bordo. Definire categorie e perimetro per installazione. [Fonte 1](https://www.rtca.org/do-160/) · [Fonte 2](https://www.rtca.org/do-178/)

**B03 · RTCA SC-243 • DO-254 / ED-80** — Contesto per l’hardware elettronico di bordo. Il documento del comitato serve a orientarsi, non sostituisce la norma. [Fonte 1](https://www.rtca.org/wp-content/uploads/2026/03/SC-243-TOR-Rev-3-Approved-2026-03-10.pdf)

**B04 · OMG ReqIF 1.2** — Scambio strutturato di requisiti, relazioni e attributi. Il profilo di scambio è da definire per progetto. [Fonte 1](https://www.omg.org/spec/ReqIF/1.2)

**B05 · OMG SysML 2.0 / Systems Modeling API 1.0** — Funzioni, interfacce e casi di analisi. Interrogazione e scambio dei modelli dove i connettori li supportano. [Fonte 1](https://www.omg.org/spec/SysML/2.0) · [Fonte 2](https://www.omg.org/spec/SystemsModelingAPI/1.0)

**B06 · ISO 10303-242:2025 • STEP AP242** — Struttura di prodotto, geometria e informazioni di fabbricazione. Verificare il sottoinsieme conservato dal traduttore. [Fonte 1](https://www.iso.org/standard/84300.html)

**B07 · ISO 10303-243:2021 • MoSSEC** — Contesto degli studi, decisioni e simulazioni. Conservare separatamente dati numerici e formati di esecuzione. [Fonte 1](https://www.iso.org/standard/72491.html)

**B08 · Modelica Association • FMI 3.0.2** — Scambio e co-simulazione di modelli dinamici. Profilo candidato da provare fra gli strumenti selezionati. [Fonte 1](https://fmi-standard.org/news/2024-11-27-fmi-2.0.5-and-3.0.2/)

**B09 · ISO 23952:2020 • QIF** — Qualità di fabbricazione e metrologia dimensionale. Per le misure funzionali occorre un contratto dedicato. [Fonte 1](https://www.iso.org/standard/77461.html)

**B10 · ISO 10303-239:2024 • PLCS** — Supporto lungo il ciclo di vita, struttura e configurazione. Valutare il profilo per gli oggetti installati. [Fonte 1](https://www.iso.org/standard/78832.html)

**B11 · AIA • S-Series e supporto al model-based engineering** — Quadro delle relazioni tra S3000L, S4000P, S2000M e S1000D. Per lo scambio servono le specifiche adottate. [Fonte 1](https://www.aia-aerospace.org/wp-content/uploads/AIA-S-Series-Support-for-MBE-White-Paper-1.pdf)

**B12 · S1000D • Issue 6, pacchetto ufficiale** — Riferimento candidato per schemi, BREX di base ed esempi SNS. Fissare issue, patch e regole applicabili prima dei DM. [Fonte 1](https://users.s1000d.org/ProductDescription.aspx?ProductID=35)

**B13 · IEC 81355-1:2024 • ICC** — Classificazione dei contenitori per genere di informazione. Nessuna assegnazione ICC senza riesame delle tabelle. [Fonte 1](https://webstore.iec.ch/en/publication/68281)

**B14 · ISO/IEC 18670:2025 • SWHID** — Identità intrinseca di artefatti software. Da integrare con registrazioni di build, caricamento e verifica. [Fonte 1](https://www.iso.org/standard/89985.html)

Fonti di perimetro • Table 4, System 21 – Environmental control, estratto fornito per questo dossier. LC-A_Configurazione-di-base_SSOT-PUB.md, proposta Q+ATLANTIDE del 14 dicembre 2026. Data di compilazione 16 dicembre 2026.
