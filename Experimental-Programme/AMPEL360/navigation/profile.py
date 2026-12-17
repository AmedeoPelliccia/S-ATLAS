"""Read the personal AMPEL360 implementation. All edges to the shared model originate in this profile."""
import json
from pathlib import Path
import build_cldb,build_x21
NAMESPACE="AMPEL360"
OWNER="Amedeo Pelliccia"
def build(root):
    ns=[];es=[]
    def add(i,t,title,summary,body,src,sns='',**fields):
        ns.append(dict(id=i,type=t,title=title,summary=summary,body=body,source=src,sns=sns,msns=[],**fields))
    def link(a,b,l):
        es.append({'from':a,'to':b,'label':l})
    def article(i,title,summary,f,kind='doc',sns=''):
        add(i,kind,title,summary,(root/f).read_text('utf-8-sig'),f,sns,article=True)
    for module in (build_cldb,build_x21):
        n,e=module.build(root)
        ns.extend(n);es.extend(e)
    dpath='studies/system-21/dossier.json'
    data=json.loads((root/dpath).read_text('utf-8-sig'))
    add('AMPEL360','programme','AMPEL360','Aircraft Master Programme for the Engineering Lifecycle',
        '### Implementazione personale di Amedeo Pelliccia\n\nLa ricerca eWTW applica S-ATLAS al sistema di controllo ambientale. Geometrie, dimostrazioni, codici dei moduli e matricole appartengono a questo profilo sperimentale.\n\nParti da **21-50** per seguire i passaggi tra strumenti. Scegli una **matricola** per verificare le descrizioni applicabili o una **staffa** per seguire le sue valutazioni.','README.md',owner='Implementazione personale di '+OWNER)
    link('AMPEL360','PROFILE','implementa')
    article('EXAMPLE-OVERVIEW','Profilo e risultati','Descrizione completa del programma sperimentale in inglese.','README.md')
    link('AMPEL360','EXAMPLE-OVERVIEW','presenta')
    add('SYSTEM-21','system','Environmental Control','Sistema 21 · Controllo ambientale',
        'Dieci voci SNS comprendono la voce generale e nove sottosistemi. Per ogni voce sono descritti sette passaggi candidati e una prova. Lo stato P0 indica la pianificazione editoriale di questo studio.',dpath,'21')
    link('AMPEL360','SYSTEM-21','studia')
    link('SYSTEM-21','SNS','adotta')
    stage_nodes=dict(R='REQ',D='DESIGN',C='ANALYSIS',P='PRODUCTION',V='VV',Q='COMPLIANCE',L='PUB')
    names=['Generale','Compressione','Distribuzione','Pressurizzazione','Riscaldamento','Raffreddamento','Regolazione della temperatura','Umidità e contaminanti','Refrigerante liquido o gassoso','ECS integrato']
    for src in data['sources']:
        add(src['id'],'reference',src['title'],src['use'],'### Riferimenti esterni\n\n'+'\n'.join(f'- [Fonte {j}]({u})' for j,u in enumerate(src['urls'],1)),dpath)
        link('REPORT-ECS',src['id'],'cita')
    routes=[]
    for name,s in zip(names,data['subsystems'], strict=True):
        sns=s['sns']; i='SNS-'+sns
        txt=f"### {s['title']}\n\n{s['scope']}\n\n**Responsabilità proposta** · {s['owner']}\n\n**Informazioni da conservare** · {', '.join(s['exchange_keys'])}\n\n### Riferimenti da valutare\n\n{s['standards']}"
        add(i,'sns',name,s['focus'],txt,dpath,sns,sub=s['title'])
        link('SYSTEM-21',i,'comprende')
        traversal=[i]
        for x in s['links']:
            code=x['stage'];st=data['stages'][code];k=x['id']
            text=f"### Cosa deve restare riconoscibile\n\n{st['contract']}\n\n### Dove si può perdere il significato\n\n{x['hypothesis_and_check']}\n\n| Campo | Valore |\n| --- | --- |\n| Ambiente | {x['environment']} |\n| Flusso | {st['path']} |\n| Riferimenti | {st['standards']} |\n| Stato | {x['status']} |"
            add(k,'handoff',st['name']+' · '+name,x['flow'],text,dpath,sns)
            link(i,k,'esamina')
            if len(traversal)>1:link(traversal[-1],k,'passaggio successivo')
            traversal.append(k);link(k,stage_nodes[code],'applica il criterio')
            for ref in st['sources']:link(k,ref,'cita')
        for ref in s['sources']:link(i,ref,'considera')
        p=s['p0'];k=p['id']
        add(k,'plan',p['dm'],'Pianificazione editoriale · '+sns,'### Illustrazione proposta\n\n'+p['illustration']+'\n\n### Condizione\n\n'+p['condition']+'\n\nQuesta voce di pianificazione non assegna alcun DMC.',dpath,sns)
        link(traversal[-1],k,'pianifica');link(k,'PUB','prepara')
        if sns=='21-50':routes.append(['21-50 · Dal requisito alla pianificazione',*traversal,k])
        t=s['test'];fld=t['field']
        add(t['id'],'test','Prova · '+name,t['scenario'],f"### Controllo sintetico\n\n| Campo | Riferimento | Alterazione |\n| --- | --- | --- |\n| `{fld}` | `{t['required'][fld]}` | `{t['invalid']}` |\n\n**Evidenza attesa** · {t['evidence']}\n\nIl confronto dei metadati non dimostra l’interoperabilità su strumenti reali.",dpath,sns)
        link(t['id'],t['gap'],'verifica');link(t['id'],'CONTRACT','prova il contratto')
    docs=[
      ('REPORT-ECS','Environmental Control','Dossier dei dieci sottosistemi SNS.','studies/system-21/S-ATLAS_21_ECS_v0.1.0.md'),
      ('REPORT-AGES','Staffa del pack','Ottimizzazione, simulazione QAOA e memoria AGES.','docs/S-ATLAS_21-50_AGES.md'),
      ('REPORT-CLDB','Schema e validazione CLDB','Lo schema, le regole e i 50 controlli.','docs/S-ATLAS_CLDB_v0.1.0.md'),
      ('REPORT-X21','Una staffa scartata torna in valutazione','Due combinazioni di staffa e supporto. Contratto storico 0.1.0.','demonstrators/x21/S-ATLAS_X21_v0.1.0.md'),
      ('REPORT-WINDOWS','Quando una staffa torna in gioco','Come può cambiare il fronte di Pareto.','experiments/21-50-windows/S-ATLAS_AGES_CLDB_21-50.md')]
    article('REPORTS','Rapporti tecnici','Cinque studi sintetici, con grafici, prove e riferimenti.','docs/REPORTS.md')
    link('AMPEL360','REPORTS','raccoglie')
    for i,title,desc,path in docs:
        article(i,title,desc,path,'report','21' if i=='REPORT-ECS' else '21-50')
        link('REPORTS',i,'include')
    for i,t,f in [
     ('ECS-GUIDE','Guida al dossier del sistema 21','studies/system-21/README.md'),
     ('SQL-GUIDE','Riproduzione della CLDB','demonstrators/cldb/README.md'),
     ('WINDOW-GUIDE','Intervalli di riesame della staffa','experiments/21-50-windows/README.md'),
     ('X21-GUIDE','Guida al profilo X21','demonstrators/x21/README.md'),
     ('X21-PORTABLE','Riproduzione portabile di X21','demonstrators/x21/PORTABLE.md'),
     ('X21','Contratto X21 · 0.2.0','demonstrators/x21/CONTRACT.md'),
     ('QAOA','QAOA e confronto classico','experiments/21-50-qaoa/README.md'),
     ('HUMIDITY','Stima di potenza e umidità in ingresso','experiments/21-50-neural-humidity/README.md'),
     ('COOLING','Capacità di raffreddamento e umidità','specs/X21_COOLING_HANDOFF.md'),
     ('ALM','Orientamento di costruzione','specs/ALM_BUILD_ORIENTATION.md'),
     ('TWIN','Gemello digitale','docs/DIGITAL_TWIN_ALIGNMENT.md'),
     ('MDO','Ottimizzazione e sostenibilità','docs/SUSTAINABILITY_AND_MDO.md'),
     ('COMFORT','Verifica della vibrazione','demonstrators/x21/COMFORT.md'),
     ('REPLAY','Guida alla riproduzione','docs/REPRODUCE.md'),
     ('CLDB-SQL','Modello SQLite','docs/CLDB.md')]:
        article(i,t,'Studio sperimentale · Documentazione tecnica.',f)
        link('EXAMPLE-OVERVIEW',i,'approfondisce')
    for a,b,l in [
       ('REPORT-ECS','ECS-GUIDE','si riproduce con'),('REPORT-WINDOWS','WINDOW-GUIDE','si riproduce con'),
       ('CLDB-SQL','SQL-GUIDE','si riproduce con'),('X21','X21-GUIDE','si riproduce con'),('X21-GUIDE','X21-PORTABLE','include'),
       ('REPORT-ECS','SYSTEM-21','documenta'),('REPORT-AGES','QAOA','confronta'),('REPORT-WINDOWS','REVIEW-921','documenta'),
       ('REPORT-CLDB','CLDB-SQL','illustra'),('CLDB-SQL','FAMILY-G1','indicizza'),('REPORT-X21','X21','precede'),
       ('SNS-21-50','X21','esemplifica'),('SNS-21-50','FAMILY-G1','studia'),('SNS-21-50','COOLING','propone'),
       ('COOLING','T50','esamina'),('COOLING','HUMIDITY','motiva'),('TWIN','HUMIDITY','valuta'),('TWIN','MDO','informa'),
       ('MDO','ALM','esplora'),('MDO','SUSTAIN','misura'),('ALM','PRODUCTION','riguarda'),('X21','CONTRACT','specializza'),
       ('X21','SAT-X21-NHA-001','applica'),('X21','REQ-COMF-21-50-001','verifica'),('COMFORT','VIB-2DOF-21-50','descrive'),
       ('SNS-21-50','SNS-21-90','contribuisce a'),
       ('AMPEL360','FAMILY-G1','confronta'),('AMPEL360','X21','dimostra'),('AMPEL360','CSDB','simula')]:
        link(a,b,l)
    for n in ns:
        if n['type']=='msn':link('AMPEL360',n['id'],'simula')
        if n['type']=='dm':link(n['id'],'DMC','usa il codice')
    for msn,series,letter in [('001','STD','A'),('004','CUSTOM','B')]:
        dm=next(n['id'] for n in ns if n['type']=='dm' and n['state']=='current' and n['sns']=='21-50' and msn in n['msns'])
        routes.append([series+' · Dal DM al percorso dei carichi','MSN-'+msn,dm,'PATH-'+series,'SIM-STRESS-2150-'+letter])
    routes.extend([['Staffa 597 · Dallo scarto alla bozza','X21-002','X21-009','X21-010','X21-012','X21-013','X21-014','X21-015',dm],
                   ['Staffa 921 · Perché torna sul fronte di Pareto','LAYOUT-933','REVIEW-921','LAYOUT-921','SCENARIO-C']])
    return ns,es,routes

