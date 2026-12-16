from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics as met
from reportlab.pdfbase.ttfonts import TTFont
from pathlib import Path
import json,validate,sys,os
from reportlab.lib.pagesizes import A4
data=validate.read('dossier.json')
cards=data['subsystems']
st=data['stages']
sources=data['sources']
log=validate.run()
Path("test-results.txt").write_text(log+'\n',encoding='utf8')
for name,file in [('R','calibri'),('B','calibrib'),('L','calibril')]:
    met.registerFont(TTFont(name,os.path.join(os.getenv('FONTDIR','C:/Windows/Fonts'),file+'.ttf')))
out="S-ATLAS_21_ECS_v"+data['version']
W,H=A4
pdf=canvas.Canvas(out+".pdf",pagesize=A4)
pdf.setTitle("S-ATLAS | 21 Environmental control | Dossier di interoperabilità")
pdf.setAuthor("S-ATLAS • Studio di architettura")
dark="#102C42"; ink="#1C3547"; muted="#476174"; teal="#006D6B"; aqua="#DDF1EC"; mid="#B9D2D1"; pale="#F0F5F7"; amber="#97511F"; cream="#FFF0E1"; white='#FFFFFF'
m=36;w=W-2*m; md=['# S-ATLAS · System 21 — Environmental control','**S-ATLAS-ECS-021 / v0.1.0 / 16 dicembre 2026 / Proposta LC-A**']; p=0; y=0
def box(x,t,b,h,color):
    pdf.setFillColor(HexColor(color));pdf.rect(x,H-t-h,b,h,stroke=0,fill=1)
def line(x,t,b,col=mid):
    box(x,t,b,0.65,col)
def width(s,f,z):return met.stringWidth(s,f,z)
def txt(x,t,s,z=10,f='R',col=ink,align='l'):
    if align=='r':x-=width(s,f,z)
    if x+width(s,f,z)>W-10:print('WIDE',p,s)
    pdf.setFillColor(HexColor(col));pdf.setFont(f,z);pdf.drawString(x,H-t-z*.81,s)
def wrap(s,b,z=10,f='R'):
    out=[]
    for part in s.split('\n'):
        a=''
        for word in part.split():
            tmp=(a+' '+word).strip()
            if width(tmp,f,z)>b and a:out.append(a);a=word
            else:a=tmp
            if width(word,f,z)>b+1:print('WORD',p,word,b)
        out.append(a)
    return out
def block(x,t,ss,z=10,f='R',col=ink,lh=1.21):
    for i,a in enumerate(ss):txt(x,t+i*z*lh,a,z,f,col)
    return t+len(ss)*z*lh
def start(cat,title,sub='',num=None):
    global p,y
    p+=1
    pdf.bookmarkPage('p'+str(p))
    pdf.addOutlineEntry((num+'   ' if num else '')+title,'p'+str(p))
    box(0,0,W,5,teal);txt(m,22,"S-ATLAS",13,'B',dark);txt(m+62,25,'/    21     ENVIRONMENTAL CONTROL',9,'B',teal)
    txt(W-m,25,cat.upper(),8.8,'B',muted,'r')
    line(m,43,w)
    line(m,798,w)
    txt(m,808,'S-ATLAS-ECS-021     /     v0.1.0     •     16 DIC 2026     /     PROPOSTA LC-A',8.4,'B',muted)
    txt(W-m,806,f'{p:02d}   /   19',10,'B',teal,'r')
    y=58
    if num:
        box(m,y,64,28,teal);txt(m+9,y+6,num,18,'B',white)
        z=22
        while width(title,'B',z)>w-75:z-=0.5
        txt(m+74,y+3,title,z,'B',dark);y+=36
    else:
        z=26
        while width(title,'B',z)>w:z-=0.5
        txt(m,y,title,z,'B',dark);y+=36
    md.append('## '+((num+' · ') if num else '')+title)
    if sub:
        y=block(m,y,wrap(sub,w,12.4,'B'),12.4,'B',teal)+10;md.append('**'+sub+'**')
def end():
    print(p,round(y), 'OVERFLOW' if y>792 else '')
    pdf.showPage()
def head(s):
    global y
    txt(m,y+3,s,13.3,'B',dark);y+=24;md.append('### '+s)
def para(s,z=11.2):
    global y
    y=block(m,y,wrap(s,w,z),z,'R',ink,1.26)+10
    md.append(s)
def note(h,s,alert=False,z=10.6):
    global y
    ss=wrap(s,w-27,z)
    ht=35+len(ss)*z*1.22
    c=amber if alert else teal
    box(m,y,w,ht,cream if alert else aqua);box(m,y,3,ht,c);txt(m+13,y+9,h,10.6,'B',c)
    block(m+13,y+24,ss,z,'R',ink,1.22);y+=ht+11;md.append('**'+h+'**  \n'+s)
def table(labels,rows,cols,z=10.5,pad=6,lh=1.2,link=False):
    global y
    cols=cols+[round(w-sum(cols),2)]
    def mk(row):return '| '+' | '.join(str(v).replace('\n',' · ').replace('|','/').strip() for v in row)+' |'
    md.append(mk(labels)+'\n'+mk(['---']*len(labels))+'\n'+'\n'.join(mk(r) for r in rows))
    box(m,y,w,22,dark);x=m
    for b,a in zip(cols,labels):
        txt(x+7,y+6,a,9.0,'B',white);x+=b
    y+=22
    for i,row in enumerate(rows):
        lines=[wrap(s,b-14,z,('B' if j==0 else 'R')) for j,(s,b) in enumerate(zip(row,cols))]
        ht=max(len(ss) for ss in lines)*z*lh+pad*2
        if not i%2:box(m,y,w,ht,pale)
        x=m
        for j,(b,ss) in enumerate(zip(cols,lines)):
            block(x+7,y+pad,ss,z,('B' if j==0 else 'R'),(teal if j==0 else ink),lh);x+=b
        if link:pdf.linkRect('',f'p{i+5}',(m,H-y-ht,W-m,H-y),relative=0,thickness=0)
        y+=ht;line(m,y,w)
    y+=12
start("Dossier di interoperabilità    /    eWTW","21   Environmental control","Dai requisiti alla pianificazione delle pubblicazioni tecniche")
para("Il primo caso da provare è il raffreddamento del pack. Se il punto di prova cambia, chi esamina la capacità dichiarata deve poter risalire al modello, all’allestimento provato e alle voci editoriali da riesaminare. Un valore in kW, da solo, non basta.",12)
note("Decisione proposta  /  iniziare dal 21-50","Usare il punto di funzionamento come identificatore comune. Mantenere aperta la scelta del ciclo e verificare la propagazione verso 21-90. Usare 21-20 come controllo indipendente solo finché portata e interfacce di distribuzione restano invariate.")
head("Indice delle dieci schede SNS")
table(["SNS","Perimetro della Table 4","Oggetto della prova","Pag."],[[c['sns'],c['title'],c['focus'],str(i+5).zfill(2)] for i,c in enumerate(cards)],[54,205,225],10.6,6.6,1.19,True)
para("Le righe dell’indice aprono le schede nel PDF. Metodo e confini alle pp. 2–4. Caso integrato, indice P0 e risultati alle pp. 15–17. Fonti e limiti alle pp. 18–19.",10.4)
note("Stato dell’analisi  /  70 passaggi da verificare","Ogni scheda espone sette rischi di perdita del significato e una prova prioritaria. I controlli già eseguiti usano dati sintetici. Nessuna anomalia è attribuita a un prodotto, a uno standard o a un fornitore senza evidenza di scambio.",True)
end()
start("01   /   Metodo","Un albero di prodotto, più viste","Che cosa conservare ora e quali collegamenti predisporre per le fasi successive")
para("L’SNS classifica la funzione. La PBS identifica la parte e la sua posizione. La stessa unità può contribuire a più funzioni. L’associazione tra SNS e oggetti di programma va quindi gestita come relazione molti-a-molti, con un responsabile per ogni dato autorevole.")
head("Ambienti proposti per la configurazione di base")
table(["Dominio","LC-A  /  sorgente da governare","Interfaccia futura da provare"],[
["Requisiti","Record versionati in Git, ID stabili di requisito, funzione e caso. KNOT per la decisione, KNU per studi ed evidenze.","RM e MBSE. Scambio ReqIF, elementi SysML v2 e accesso API se supportato."],
["Definizione","PBS esistente e CAD sorgente. FreeCAD o generatore CadQuery con parametri, dichiarando quale si modifica.","PDM/PLM. Esportazione STEP, confronto di occorrenze, attributi e viste dopo reimportazione."],
["Calcolo","Python o Modelica, manifest degli input e dipendenze. Separare script di analisi e codice installato a bordo.","CAE, gestione delle simulazioni e co-simulazione. Qualificare i collegamenti per versione."],
["Produzione","Esempi sintetici di posizione, operazione, seriale, lotto e deviazione. Nessuna MBOM autonoma in LC-A.","Distinta produttiva derivata, MES e gestione qualità. Collegare l’as-built alla definizione."],
["V&V e conformità","Registro dei criteri, casi, esecuzioni ed evidenze. Stato aperto quando manca un input o una giustificazione.","Banco o HIL, gestione prove e dossier di conformità. Identificare l’articolo as-tested."],
["Supporto","Vista TPuBS riferita alla PBS, indice DMRL preliminare e piano figure. Una voce editoriale può servire più task.","LSA e CSDB. Applicabilità, dati XML, controlli XSD e BREX, validazione tecnica e IETP."]],[100,212],10.65,7.8)
head("Perimetro eWTW")
para("Si adotta come ipotesi la proposta LC-A del 14 dicembre 2026. Una configurazione attiva e una versione di riferimento per programma. Git conserva la storia. Gli ID sintetici del dossier non creano parti, varianti cliente o baseline aggiuntive.")
note("Criterio di applicabilità","Registrare per ciascuna funzione lo stato proposta, allocata, condivisa, esclusa con motivazione o da decidere. Per una funzione esclusa conservare decisione e criterio di riapertura. Le tecnologie e gli ambienti elencati sono candidati.",False)
end()
start("02   /   Digital thread","Sette passaggi da controllare","Come leggere i codici R, D, C, P, V, Q e L nelle dieci schede")
para("Le righe sono punti di controllo. V&V e conformità si pianificano già con il requisito. Produzione e certificazione usano evidenze distinte e possono avanzare in parallelo. Ogni scheda aggiunge ai riferimenti comuni quelli propri della funzione.")
table(["ID","Percorso","Contratto minimo di scambio","Riferimenti"],[[k,v["path"],v["contract"],v["standards"]+'\n'+' · '.join(v['sources'])] for k,v in st.items()],[30,102,249],10.25,7)
para("¹ DO-160 riguarda prove ambientali di apparati. Le prove del sistema ECS installato hanno obiettivi propri. Per il software e l’hardware elettronico di bordo, valutare DO-178C e DO-254 in funzione del perimetro di assurance. Nessun livello è assegnato qui.",10.1)
head("Identità da far viaggiare insieme al dato")
para("Il record di scambio conserva ID e revisione della sorgente, tipo di relazione, ID di destinazione, configurazione, condizione operativa, significato fisico, unità, tolleranza, origine del criterio, responsabile e stato. Per un risultato si aggiungono esecuzione e impronte degli input.")
note("Regola di modifica","Confrontare i record prima e dopo l’importazione. Se manca un campo essenziale, sospendere l’uso a valle. Se cambia una sorgente, aprire il riesame delle sole dipendenze dimostrate. La decisione di rilascio resta al ruolo competente.")
end()
start("03   /   Allocazione","Confini tra funzioni condivise","Una relazione funzionale aggiuntiva non richiede una nuova parte")
table(["Interfaccia","Criterio di allocazione proposto","Controllo sulla PBS"],[
["21-00 / 90","La vista generale possiede l’indice comune. L’integrazione possiede requisiti emergenti, modi e prove di più sottosistemi.","Nessun duplicato di parti o manuali per la sola presenza di viste diverse."],
["21-10 / 30","La sorgente fornisce aria. Il controllo cabina governa pressione, valvole e indicazioni pertinenti.","Separare la mappa compressore dal profilo cabina e collegarli mediante stazione e scenario."],
["21-20 / 30 / 60","Classificare le valvole secondo la funzione controllata. Per attuazione condivisa, conservare più legami alla stessa occorrenza.","Verificare funzione primaria, autorità di comando e rinvii incrociati."],
["21-20 / 80 / 90","Aria distribuita ai rack, servizio di refrigerante e capacità integrata sono tre viste possibili della stessa utenza.","Un solo ID per il rack. Porte e servizi distinti. Esplicitare l’interfaccia col proprietario dell’apparato."],
["21-40 / 50 / 60","Riscaldamento e raffreddamento comprendono i comandi locali. La regolazione di zona coordina gli attuatori.","Un pack condiviso ha una definizione fisica. Collegare anche le funzioni che non generano una parte."],
["21-50 / 70","La condensazione può contribuire al trattamento dell’aria. Identificare separatamente il requisito di rimozione dell’umidità.","Separatore e scarico si contano una volta. Riconciliare bilancio energetico e di acqua."],
["21-80 / altre reti","Attribuire il servizio secondo utenza e confine contrattuale, compresi eventuali scambi con sistemi esterni all’ECS.","Non estendere il circuito alle reti di propulsione senza un’interfaccia approvata."]],[108,219],10.8,7.5)
head("Cosa resta da decidere")
para("L’estratto fornito della Table 4 governa titoli e perimetro. Guarnizioni, disappannamento, anti-g, guide d’onda e trattamenti speciali restano nel catalogo SNS. Per il dimostratore civile la loro presenza va motivata caso per caso. Il solo codice di sistema non stabilisce l’installazione.")
note("Regola di tracciabilità","Registrare l’alias del programma separatamente dal codice SNS. Il riferimento locale 021-510 serve per trovare l’e-pack. DMC, InfoCode, ICC e identificativi delle illustrazioni richiedono una decisione distinta sulle regole applicabili.",True)
end()
for c in cards:
    num=c['sns']
    start("Scheda funzionale    /    "+num,c["title"],c["focus"],num)
    para(c["scope"],10.8)
    note("Riferimenti specifici   /   "+'  '.join(c["sources"]),c["standards"],False,10.05)
    t=c['test']
    rows=[[a['id']+'\n'+st[a['stage']]['name'],a['environment']+'\n'+a['flow'],a['hypothesis_and_check']] for a in c['links']]
    table(["ID e fase","Ambiente e informazione trasferita","Gap ipotizzato e controllo proposto"],rows,[77,222],10.25,6.3,1.18)
    note(t['id']+'   /   '+t['gap']+'    •    '+c['owner'],t['scenario']+'  Evidenza attesa — '+t['evidence'],True,10.25)
    para("Attributi da conservare  /  "+", ".join(c["exchange_keys"])+".",10.35)
    o=c['p0']
    para(o['id']+'   /   '+o['dm']+'   •   '+o['illustration']+'. '+o['condition']+'.',10.3)
    end()
start("04   /   Caso pilota","21-50   Dal requisito alla voce P0","Esempio sintetico di riesame per un cambio del punto di prova")
para("Si supponga di voler dimostrare la capacità frigorifera totale alle stazioni dichiarate del pack. Il requisito rimane aperto fino alla definizione del valore, delle condizioni, delle tolleranze e della regola di accettazione. Qui si prova soltanto l’identità del punto.")
head("Scheda minima del punto CP-A")
table(["Gruppo di dati","Dati da vincolare nella futura prova fisica"],[
["Requisito e criterio","ID e revisione, modo, regime, capacità totale o sensibile, unità, tolleranza, incertezza ammissibile e fonte del criterio."],
["Stazioni e aria","Identità di ingresso e uscita, pressione e temperatura con rispettiva definizione, umidità e base di portata. Dichiarare se riferita ad aria secca o umida."],
["Scambio energetico","Bilancio adottato, trattamento della condensa, condizioni del dissipatore e potenza assorbita. Esplicitare confini e ipotesi prima di confrontare i risultati."],
["Configurazione","Modello, revisione, solver, proprietà, dati di ingresso, allestimento provato, strumenti e tarature. Identificare la tecnologia solo se selezionata."]],[128],10.5,6)
head("Se cambia CP-A, quali oggetti tornano in riesame?")
table(["Nodo","Dipende da","Azione prevista nel caso dimostrativo"],[
["RUN-50","CP-A","Ripetere il calcolo e registrare input, versione ed esito."],
["EV-50","RUN-50","Rivalutare se il rapporto copre il nuovo punto e il criterio."],
["INT-90","EV-50","Riesaminare lo scenario che utilizza la prestazione del pack."],
["P0-50 / P0-90","EV-50 / INT-90","Riesaminare descrizioni e figure dipendenti, senza rilascio."],
["P0-20","Indipendente¹","Mantenere invariata la voce solo nel grafo di prova."]],[108,103],10.5,6.4)
para("Nel campione, CP-A indica soltanto l’identità del punto. Il controllo fisico richiederà anche il confronto degli attributi e delle unità della scheda, persino quando l’identificativo rimane invariato.",10.6)
para("¹ Se cambiano anche portata, condizioni alle porte o geometria della rete, aggiungere il legame con 21-20 e ripetere l’analisi. Un grafo incompleto produce falsi negativi.",10.15)
note("Decisione aperta   /   KNOT-EWTW-ECS-001","Usare lo stesso contratto esterno per confrontare ciclo ad aria, a vapore o combinato. Conservare gli studi come evidenze distinte. Il dossier non seleziona il ciclo e non crea una configurazione fisica per ogni alternativa.",True,10.2)
end()
start("05   /   Pubblicazioni","Indice editoriale preliminare P0","Dieci proposte DMRL con illustrazioni e condizioni di apertura")
para("Ogni voce rappresenta un bisogno informativo. Una singola voce potrà generare più Data Module, oppure convergere con un’altra. I codici P0 sono chiavi locali. La numerazione DMC e ICN resta da definire con le business rules di progetto.")
table(["ID","Contenuto candidato","Figura da pianificare","Prerequisito o vincolo"],[[s['p0'][k] for k in ['id','dm','illustration','condition']] for s in cards],[52,148,147],10,5.5)
head("Dalla funzione al contenuto pubblicabile")
para("Per la descrizione, legare funzione e interfaccia alla fonte di progetto. Per una procedura aggiungere il task analizzato, le risorse e i criteri autorizzati. Per i ricambi associare posizione, P/N ed eventuali sostituzioni approvate. Una figura deve identificare le occorrenze corrette.",10.65)
note("Controllo prima della redazione","Verificare origine e stato di ogni valore. I limiti di progetto, i limiti di collaudo di produzione e le soglie in servizio hanno finalità diverse. Una modifica avvia il riesame delle voci interessate. L’eventuale rilascio richiede le approvazioni previste.",False,10.3)
end()
start("06   /   Prove e priorità","Esito dei controlli sintetici","Eseguiti con validate.py sui record di esempio inclusi nel pacchetto")
para("Il validatore confronta SNS, baseline, oggetto e un campo discriminante per scheda. Per ogni caso verifica un record coerente, uno con campo alterato e uno con campo assente. I valori sono simboli di prova locali e non identificano hardware o dati di volo reali.",10.9)
table(["ID","Campo confrontato","Valore atteso","Valore respinto","Esito¹"],[[c['test']['id'],c['test']['field'],c['test']['required'][c['test']['field']],c['test']['invalid'],'3 / 3'] for c in cards],[41,126,133,126],10.3,5.9)
para("¹ Tutti e 30 i confronti hanno dato l’esito previsto. Il caso aggiuntivo di propagazione raggiunge cinque nodi dipendenti e lascia invariato il controllo P0-20. I controlli non verificano la completezza del grafo reale, la fisica dell’ECS o la validità dei criteri.",10.35)
head("Primo esperimento con strumenti reali")
para("1. Il responsabile del pack identifica una KNU con il punto documentato e il requisito sorgente. Il responsabile V&V registra il criterio e prepara un rapporto di prova simulato, distinto dalla previsione.",10.6)
para("2. Esportare dal modello e reimportare nell’ambiente ricevente. Variare solo il riferimento CP. Conservare file iniziali e finali, versioni degli strumenti, log e differenze. Ripetere lo scambio con una condizione fisica diversa a ID invariato.",10.6)
para("3. Il responsabile pubblicazioni confronta le voci P0 attese con quelle segnalate. Chiudere il gap solo se il caso valido passa, i casi alterati sono rilevati e ogni impatto o esclusione è spiegabile. Registrare eventuali falsi positivi e negativi.",10.6)
note("Stato dei 70 passaggi","Tutti da verificare su scambio reale. Classificare ogni esito come preservato, perdita riprodotta, non conclusivo o non applicabile con motivazione. Separare limiti della norma, del profilo, dello strumento, dei dati e del processo.",True,10.2)
end()
for group,title,subtitle in [('A',"Requisiti e riferimenti ECS","A  /  Aeronavigabilità e criteri tecnici"),('B',"Standard e dati di scambio","B  /  Sviluppo, modelli, produzione e supporto")]:
    start("07   /   Registro delle fonti",title,subtitle)
    if group=='A':
        para("I paragrafi EASA sono una selezione per lo studio civile CS-25. I testi Easy Access di lavoro e la pagina dell’emendamento 28 non costituiscono una base concordata. Controllare edizioni, applicabilità e mezzi di rispondenza prima di ogni uso formale.",10.5)
    else:
        para("Le schede pubbliche confermano lo scopo dei riferimenti. La mappa dei campi, le edizioni di programma e le regole di scambio sono ancora da concordare. Il registro non attesta un audit integrale delle norme a pagamento.",10.5)
    for s in sources:
        if not s['id'].startswith(group):continue
        ss=wrap(s["use"],w-45,9.95)
        ht=25+len(ss)*11.25
        line(m,y,w)
        txt(m+1,y+5,s['id'],10,'B',teal)
        txt(m+39,y+5,s['title'],10.45,'B',dark)
        block(m+39,y+18,ss,9.95,'R',muted,1.13)
        links=[]
        for j,url in enumerate(s['urls']):
            right=W-m-54*(len(s['urls'])-1-j)
            txt(right,y+5,'Fonte '+str(j+1)+' ↗',9.15,'B',teal,'r')
            pdf.linkURL(url,(right-47,H-y-16,right,H-y),relative=0,thickness=0)
            links.append('[Fonte '+str(j+1)+']('+url+')')
        md.append("**"+s["id"]+" · "+s["title"]+"** — "+s["use"]+" "+' · '.join(links))
        y+=ht+1
    y+=9
    if group=='A':para("Le SAE ARP sono raccomandazioni tecniche. Gli AIR forniscono informazioni di contesto. La selezione delle prove e i criteri di accettazione restano di competenza del programma.",9.9)
    else:para("Fonti di perimetro • Table 4, System 21 – Environmental control, estratto fornito per questo dossier. LC-A_Configurazione-di-base_SSOT-PUB.md, proposta Q+ATLANTIDE del 14 dicembre 2026. Data di compilazione 16 dicembre 2026.",9.9)
    end()
pdf.save()
Path(out+'.md').write_text('\n\n'.join(md)+'\n',encoding='utf8')

