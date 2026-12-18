"""Read the personal AMPEL360 implementation. All edges to the shared model originate in this profile."""
import json
from pathlib import Path
import build_cldb,build_x21,build_wd05
NAMESPACE="AMPEL360"
OWNER="Amedeo Pelliccia"
def build(root):
    ns=[];es=[]
    def add(i,t,title,summary,body,src,sns='',msns=(),**fields):
        ns.append(dict(id=i,type=t,title=title,summary=summary,body=body,source=src,sns=sns,msns=list(msns),**fields))
    def link(a,b,l):
        es.append({'from':a,'to':b,'label':l})
    def article(i,title,summary,f,kind='doc',sns='',**fields):
        add(i,kind,title,summary,(root/f).read_text('utf-8-sig'),f,sns,article=True,**fields)
    for module in (build_cldb,build_x21):
        n,e=module.build(root)
        ns.extend(n);es.extend(e)
    dpath='studies/system-21/dossier.json'
    data=json.loads((root/dpath).read_text('utf-8-sig'))
    add('AMPEL360','programme','AMPEL360','Aircraft Master Programme for the Engineering Lifecycle',
        '### Personal implementation by Amedeo Pelliccia\n\nThe eWTW study applies S-ATLAS to the environmental control system. Its bracket layouts, demonstrators, Data Module Codes and aircraft serial numbers belong to this experimental profile.\n\nStart at **21-50** to trace the handoffs between tools. Choose a **serial number** to see which descriptions apply or a **bracket** to trace its assessments.','README.md',owner='Personal implementation by '+OWNER)
    link('AMPEL360','PROFILE','implements')
    article('EXAMPLE-OVERVIEW','Profile and results','Full description of the experimental programme.','README.md')
    link('AMPEL360','EXAMPLE-OVERVIEW','presents')
    add('SYSTEM-21','system','Environmental Control','System 21 · Environmental control',
        'The ten SNS entries cover general information and nine subsystems. Each entry describes seven proposed handoffs and one test. P0 denotes the publication planning stage in this study.',dpath,'21')
    link('AMPEL360','SYSTEM-21','examines')
    link('SYSTEM-21','SNS','uses')
    stage_nodes=dict(R='REQ',D='DESIGN',C='ANALYSIS',P='PRODUCTION',V='VV',Q='COMPLIANCE',L='PUB')
    names=['General','Compression','Distribution','Pressurisation control','Heating','Cooling','Temperature control','Moisture and air contaminants','Liquid or gas coolant','Integrated ECS']
    for src in data['sources']:
        add(src['id'],'reference',src['title'],src['use'],'### External references\n\n'+'\n'.join(f'- [Source {j}]({u})' for j,u in enumerate(src['urls'],1)),dpath)
        link('REPORT-ECS',src['id'],'cites')
    routes=[]
    lifecycle_epochs(root, add, link, article, routes)
    for name,s in zip(names,data['subsystems'], strict=True):
        sns=s['sns']; i='SNS-'+sns
        txt=f"### {s['title']}\n\n{s['scope']}\n\n**Proposed owner** · {s['owner']}\n\n**Information to retain** · {', '.join(s['exchange_keys'])}\n\n### References to assess\n\n{s['standards']}"
        add(i,'sns',name,s['focus'],txt,dpath,sns,sub=s['title'])
        link('SYSTEM-21',i,'covers')
        traversal=[i]
        for x in s['links']:
            code=x['stage'];st=data['stages'][code];k=x['id']
            text=f"### What the handoff must preserve\n\n{st['contract']}\n\n### Where meaning can be lost\n\n{x['hypothesis_and_check']}\n\n| Field | Value |\n| --- | --- |\n| Environment | {x['environment']} |\n| Data flow | {st['path']} |\n| References | {st['standards']} |\n| Status | {x['status']} |"
            add(k,'handoff',st['name']+' · '+name,x['flow'],text,dpath,sns)
            link(i,k,'examines')
            if len(traversal)>1:link(traversal[-1],k,'leads to')
            traversal.append(k);link(k,stage_nodes[code],'applies the criteria for')
            for ref in st['sources']:link(k,ref,'cites')
        for ref in s['sources']:link(i,ref,'considers')
        p=s['p0'];k=p['id']
        add(k,'plan',p['dm'],'Publication planning · '+sns,'### Proposed illustration\n\n'+p['illustration']+'\n\n### Condition\n\n'+p['condition']+'\n\nThis planning entry leaves the DMC unassigned.',dpath,sns)
        link(traversal[-1],k,'plans');link(k,'PUB','prepares for')
        if sns=='21-50':routes.append(['21-50 · From requirements to publication planning',*traversal,k])
        t=s['test'];fld=t['field']
        add(t['id'],'test','Test · '+name,t['scenario'],f"### Synthetic check\n\n| Field | Reference value | Altered value |\n| --- | --- | --- |\n| `{fld}` | `{t['required'][fld]}` | `{t['invalid']}` |\n\n**Expected evidence** · {t['evidence']}\n\nA metadata comparison alone cannot establish interoperability between actual tools.",dpath,sns)
        link(t['id'],t['gap'],'checks');link(t['id'],'CONTRACT','tests the contract')
    docs=[
      ('REPORT-ECS','Environmental Control','Dossier covering all ten SNS entries.','studies/system-21/S-ATLAS_21_ECS_v0.1.0.md'),
      ('REPORT-AGES','Cooling pack bracket','Optimisation, QAOA simulation and AGES memory.','docs/S-ATLAS_21-50_AGES.md'),
      ('REPORT-CLDB','CLDB schema and validation','The schema, rules and 50 checks.','docs/S-ATLAS_CLDB_v0.1.0.md'),
      ('REPORT-X21','Reassessing a rejected bracket','Two bracket and support combinations under the earlier contract, version 0.1.0.','demonstrators/x21/S-ATLAS_X21_v0.1.0.md'),
      ('REPORT-WINDOWS','When to reconsider a bracket','How the Pareto front can change.','experiments/21-50-windows/S-ATLAS_AGES_CLDB_21-50.md')]
    article('REPORTS','Technical reports','Five studies using synthetic data, with charts, tests and references.','docs/REPORTS.md')
    link('AMPEL360','REPORTS','collects')
    for i,title,desc,path in docs:
        article(i,title,desc,path,'report','21' if i=='REPORT-ECS' else '21-50')
        link('REPORTS',i,'includes')
    for i,t,f in [
     ('ECS-GUIDE','Guide to the System 21 dossier','studies/system-21/README.md'),
     ('SQL-GUIDE','Reproducing the CLDB study','demonstrators/cldb/README.md'),
     ('WINDOW-GUIDE','Load intervals for bracket reassessment','experiments/21-50-windows/README.md'),
     ('X21-GUIDE','X21 profile guide','demonstrators/x21/README.md'),
     ('X21-PORTABLE','Portable X21 replay','demonstrators/x21/PORTABLE.md'),
     ('X21','X21 contract · 0.2.0','demonstrators/x21/CONTRACT.md'),
     ('QAOA','QAOA and classical optimisation','experiments/21-50-qaoa/README.md'),
     ('HUMIDITY','Power estimation and inlet humidity','experiments/21-50-neural-humidity/README.md'),
     ('COOLING','Cooling capacity and humidity','specs/X21_COOLING_HANDOFF.md'),
     ('ALM','Build orientation','specs/ALM_BUILD_ORIENTATION.md'),
     ('TWIN','Digital twin','docs/DIGITAL_TWIN_ALIGNMENT.md'),
     ('MDO','Optimisation and sustainability','docs/SUSTAINABILITY_AND_MDO.md'),
     ('COMFORT','Vibration check','demonstrators/x21/COMFORT.md'),
     ('REPLAY','Reproduction guide','docs/REPRODUCE.md'),
     ('CLDB-SQL','SQLite model','docs/CLDB.md')]:
        article(i,t,'Experimental study · Technical documentation.',f)
        link('EXAMPLE-OVERVIEW',i,'explores')
    for a,b,l in [
       ('REPORT-ECS','ECS-GUIDE','can be reproduced with'),('REPORT-WINDOWS','WINDOW-GUIDE','can be reproduced with'),
       ('CLDB-SQL','SQL-GUIDE','can be reproduced with'),('X21','X21-GUIDE','can be reproduced with'),('X21-GUIDE','X21-PORTABLE','includes'),
       ('REPORT-ECS','SYSTEM-21','documents'),('REPORT-AGES','QAOA','compares'),('REPORT-WINDOWS','REVIEW-921','documents'),
       ('REPORT-CLDB','CLDB-SQL','illustrates'),('CLDB-SQL','FAMILY-G1','indexes'),('REPORT-X21','X21','predates'),
       ('SNS-21-50','X21','illustrates'),('SNS-21-50','FAMILY-G1','examines'),('SNS-21-50','COOLING','proposes'),
       ('COOLING','T50','examines'),('COOLING','HUMIDITY','motivates'),('TWIN','HUMIDITY','assesses'),('TWIN','MDO','informs'),
       ('MDO','ALM','explores'),('MDO','SUSTAIN','measures'),('ALM','PRODUCTION','relates to'),('X21','CONTRACT','specialises'),
       ('X21','SAT-X21-NHA-001','applies'),('X21','REQ-COMF-21-50-001','checks'),('COMFORT','VIB-2DOF-21-50','describes'),
       ('SNS-21-50','SNS-21-90','contributes to'),
       ('AMPEL360','FAMILY-G1','compares'),('AMPEL360','X21','demonstrates'),('AMPEL360','CSDB','simulates')]:
        link(a,b,l)
    for n in ns:
        if n['type']=='msn':link('AMPEL360',n['id'],'simulates')
        if n['type']=='dm':link(n['id'],'DMC','uses the code')
    for msn,series,letter in [('001','STD','A'),('004','CUSTOM','B')]:
        dm=next(n['id'] for n in ns if n['type']=='dm' and n['state']=='current' and n['sns']=='21-50' and msn in n['msns'])
        routes.append([series+' · From the DM to the load path','MSN-'+msn,dm,'PATH-'+series,'SIM-STRESS-2150-'+letter])
    routes.extend([['Bracket 597 · From rejection to draft','X21-002','X21-009','X21-010','X21-012','X21-013','X21-014','X21-015',dm],
                   ['Bracket 921 · Why it returns to the Pareto front','LAYOUT-933','REVIEW-921','LAYOUT-921','SCENARIO-C']])
    build_wd05.integrate(root,add,link,article,routes)
    review_studies(article,add,link,routes)
    documentation_gates(add, link, article, routes)
    return ns,es,routes


def documentation_gates(add, link, article, routes):
    """Keep the two serial-specific walks attached to the original X21 records."""
    folder = 'demonstrators/documentation-21-50/'
    serials = ('003', '004')
    article('DOC-2150', '21-50 · Documentation before flight and delivery',
            'Trace both L-BREX gates to the applicable cooling pack support description.',
            folder + 'README.md', sns='21-50', msns=serials, shortcut='21-50 · Documentation gates',
            registerPath=folder + 'documentation.html', registerLabel='Explorer')
    add('DOC-2150-REPORT', 'evidence', '21-50 · Documentation replay',
        'Compare the two aircraft and their applicable draft Data Modules.',
        'Open **Source** to inspect the recorded findings. The checks are simulated. '
        'No result releases a publication, authorises a flight or accepts a delivery.',
        folder + 'report.json', '21-50', msns=serials, detailFirst=True)
    link('STUDIES', 'DOC-2150', 'explains how to reproduce')
    link('DOC-2150', 'WD08-DOCS', 'illustrates')
    link('DOC-2150', 'WD08-DOC-RULES', 'applies')
    link('DOC-2150', 'DOC-2150-REPORT', 'records the checks in')
    link('LC-F', 'DOC-2150', 'uses the FIRST_FLIGHT example in')
    link('LC-J', 'DOC-2150', 'uses the DELIVERY example in')
    for msn, series, variant, bracket, support, load_path in [
        ('003', 'STD', 'A', '682', 'SUP-I',
         'The cooling pack mounting frame is both the NHA and the first load receiver.'),
        ('004', 'CUSTOM', 'B', '597', 'SUP-L',
         'The cooling pack installation assembly is the NHA. The cabin floor crossbeam receives the loads.'),
    ]:
        card = 'DOC-2150-' + msn
        dm = f'DMC-AMPEL360-{variant}-21-50-0100-00A-040A-A_000-02_EN-US'
        add(card, 'review', f'MSN {msn} · {series} documentation checks',
            f'SIM-2150-{bracket} · {support} · {load_path}',
            f'**FIRST_FLIGHT** · Compare Configuration Zero with the planned test installation. '
            f'Check that the controlled flight and ground instructions cover {support} and every difference.\n\n'
            f'**DELIVERY** · Reconcile the complete set of released issues and recipient access for MSN {msn}. '
            f'Trace the load statement to the {series} engineering record, then inspect the XML of '
            f'`{dm}`. This unverified draft alone cannot satisfy either check.',
            folder + 'README.md', '21-50', msns=(msn,))
        link('DOC-2150-REPORT', 'MSN-' + msn, 'includes checks for')
        link('MSN-' + msn, card, 'is reviewed in')
        link(card, 'PATH-' + series, 'checks the receiver against')
        link(card, dm, 'examines the unverified draft')
        routes.append([f'MSN {msn} · FIRST_FLIGHT and DELIVERY to DM {variant}',
                       'WD08-DOC-RULES', 'DOC-2150', 'DOC-2150-REPORT', 'MSN-' + msn,
                       card, 'PATH-' + series, dm])


def review_studies(article, add, link, routes):
    """Keep replay results distinct from the original signed delivery events."""
    for key, title, summary, path, options in [
        ("STUDIES", "21-50 · Reproduction guide", "Choose a study and its verification procedure.",
         "demonstrators/README.md", {"shortcut": "21-50 · Reproduce studies"}),
        ("WD06-VISION", "WD06 · Programme vision", "Historical programme proposal and terminology.",
         "AMPEL360_Squared_WD06.md", {}),
        ("WD06-CASE", "WD06 · Retrospective checks", "Compare rule findings with the original WD05 receipts.",
         "demonstrators/wd06-21-50/README.md",
         {"shortcut": "WD06 · Historical checks", "registerLabel": "Explorer",
          "registerPath": "demonstrators/wd06-21-50/AMPEL360_21-50_PLCS2_WD06.html"}),
        ("WD07-CASE", "WD07 · Rule and quantity checks", "Compare signed receipts, rule findings and quantitative results in 70 cases.",
         "demonstrators/wd07-21-50/README.md",
         {"shortcut": "WD07 · 70 cases", "registerLabel": "Explorer",
          "registerPath": "demonstrators/wd07-21-50/AMPEL360_21-50_LBREX_WD07.html"}),
        ("WD07-SELECTORS", "WD07 · Evidence selectors", "Trace a projected fact back to the file and field that supplied it.",
         "demonstrators/wd07-21-50/SELECTORS.md", {}),
        ("WD07-STATIC", "WD07 · Deflection study", "Check the provenance and limits of the archived static calculations.",
         "demonstrators/wd07-21-50/legacy/README.md", {}),
        ("WD08-CASE", "WD08 · Receiving tasks", "Compare the criteria in events 004 and 009 and reproduce selective policy replay.",
         "demonstrators/wd08-21-50/README.md", {"shortcut": "WD08 · Receiving tasks"}),
        ("WD08-RECEIVER", "WD08 · Verification coverage", "Trace the task from a contract to the outstanding physical evidence for event 009.",
         "demonstrators/wd08-21-50/RECEIVER.md", {}),
        ("WD08-QUANTITIES", "WD08 · Deflection margin", "Review the effect of a missing or hypothetical guard on the margin of layout 597.",
         "demonstrators/wd08-21-50/QUANTITIES.md", {}),
        ("FREECAD-CASE", "FreeCAD · Which rib changed?", "Compare two recorded previews with equal volume changes. Check the selected rib and both mounting interfaces.",
         "demonstrators/freecad-21-50/README.md",
         {"shortcut": "FreeCAD · Rib previews", "registerLabel": "Explorer",
          "registerPath": "demonstrators/freecad-21-50/S-ATLAS_FreeCAD_21-50.html"}),
        ("AGES-CASE", "AGES · Reassessing the support", "Follow a rejected candidate from the CLDB to a proposal for human review.",
         "demonstrators/ages-21-50/README.md", {"shortcut": "AGES · 21-50 ontology"}),
    ]:
        article(key, title, summary, path, sns="21-50", **options)
    for key, title, folder, name in [
        ("WD07-ARCHIVE", "WD07 · Compare the archive", "wd08", "compare_archive.py"),
        ("WD08-CONTRACTS", "Receiver contracts", "wd08", "receiver_contracts.json"),
        ("WD08-PLAN", "Verification planning", "wd08", "receiver08.py"),
        ("WD08-GUARD", "Deflection guard", "wd08", "quantity_review.py"),
        ("FREECAD-PROFILE", "Design preview profile", "freecad", "skill-profile.json"),
        ("FREECAD-VALIDATOR", "Native model validator", "freecad", "validator.py"),
        ("FREECAD-EXTRACT", "Observation projection", "freecad", "observations.py"),
        ("FREECAD-OBSERVATIONS", "Recorded quantities", "freecad", "observations.json"),
        ("FREECAD-DOCUMENT-TEST", "Native document tests", "freecad", "test_document.py"),
        ("FREECAD-MESH-TEST", "Mesh integrity tests", "freecad", "test_mesh.py"),
        ("FREECAD-QUANTITY-TEST", "Quantity projection tests", "freecad", "test_observations.py"),
    ]:
        kind = "test" if name.startswith("test_") else "evidence" if key == "FREECAD-OBSERVATIONS" else "reference"
        add(key, kind, title, f"21-50 · {name}", "Open **Source** to inspect the recorded file. The reader executes no study code.",
            f"demonstrators/{folder}-21-50/{name}", sns="21-50", detailFirst=True)
    link("AMPEL360", "STUDIES", "provides instructions in")
    link("SNS-21-50", "STUDIES", "is explored in")
    for case in ["WD05-CASE", "WD06-CASE", "WD07-CASE", "WD08-CASE", "FREECAD-CASE", "AGES-CASE"]:
        link("STUDIES", case, "explains how to reproduce")
    for source, target, label in [
        ("WD06-CASE", "WD06", "applies"),
        ("WD06-CASE", "WD05-CASE", "replays the signed evidence from"),
        ("WD06-CASE", "WD06-VISION", "uses terminology from"),
        ("WD07-CASE", "WD06-CASE", "extends the checks in"),
        ("WD07-CASE", "WD07", "applies"),
        ("WD07-CASE", "ENGINE07", "uses"),
        ("WD07-CASE", "WD07-SELECTORS", "derives facts through"),
        ("WD07-CASE", "WD07-STATIC", "compares quantities from"),
        ("WD07-STATIC", "LAYOUT-597", "includes deflection predictions for"),
        ("WD08-CASE", "WD07-CASE", "uses the evidence from"),
        ("WD08-CASE", "WD08-API", "tests a prerequisite from"),
        ("WD08-CASE", "WD08-CHECKER", "tests selective replay from"),
        ("WD08-CASE", "EVT-2150-004", "reads the prediction criterion from"),
        ("WD08-CASE", "EVT-2150-009", "reads the coverage criterion from"),
        ("FREECAD-CASE", "WD08-SKILLS", "tests a preview skill proposed in"),
        ("FREECAD-CASE", "DESIGN", "illustrates controlled edits in"),
        ("WD07-CASE", "WD07-ARCHIVE", "can be compared with the earlier archive using"),
        ("WD08-CASE", "WD08-RECEIVER", "examines coverage in"),
        ("WD08-RECEIVER", "WD08-CONTRACTS", "uses"),
        ("WD08-PLAN", "WD08-CONTRACTS", "checks"),
        ("WD08-PLAN", "EVT-2150-009", "reads the plan from"),
        ("WD08-PLAN", "EVT-2150-004", "compares with predictions from"),
        ("WD08-CASE", "WD08-QUANTITIES", "examines uncertainty in"),
        ("WD08-QUANTITIES", "WD07-STATIC", "reuses the recorded margin from"),
        ("WD08-QUANTITIES", "WD08-GUARD", "runs illustrative guards with"),
        ("WD08-GUARD", "ENGINE07", "evaluates predicates with"),
        ("FREECAD-CASE", "FREECAD-PROFILE", "uses"),
        ("FREECAD-PROFILE", "WD08-PREVIEW", "uses the profile schema in"),
        ("FREECAD-PROFILE", "FREECAD-VALIDATOR", "identifies"),
        ("FREECAD-CASE", "FREECAD-EXTRACT", "projects measurements with"),
        ("FREECAD-EXTRACT", "FREECAD-OBSERVATIONS", "produces"),
        ("FREECAD-DOCUMENT-TEST", "FREECAD-VALIDATOR", "tests"),
        ("FREECAD-MESH-TEST", "FREECAD-CASE", "checks the viewer for"),
        ("FREECAD-QUANTITY-TEST", "FREECAD-EXTRACT", "tests"),
        ("AGES-CASE", "AGES-OWL", "instantiates"),
        ("AGES-CASE", "REPORT-CLDB", "uses the study described in"),
        ("AGES-CASE", "LAYOUT-341", "illustrates reassessment of"),
    ]:
        link(source, target, label)
    routes.extend([
        ["21-50 · From signed records to policy replay", "WD05-CASE", "WD06-CASE", "WD07-CASE", "WD08-CASE"],
        ["21-50 · Do the two criteria agree?", "EVT-2150-004", "WD08-CASE", "EVT-2150-009"],
        ["21-50 · Did the assistant edit the intended rib?", "STUDIES", "FREECAD-CASE", "WD08-SKILLS"],
        ["21-50 · What remains to verify?", "EVT-2150-009", "WD08-PLAN", "WD08-CONTRACTS", "WD08-RECEIVER"],
        ["21-50 · Does the deflection margin cover the guard?", "WD07-STATIC", "WD08-QUANTITIES", "WD08-GUARD", "ENGINE07"],
        ["21-50 · From the preview profile to recorded quantities", "WD08-PREVIEW", "FREECAD-PROFILE", "FREECAD-CASE", "FREECAD-EXTRACT", "FREECAD-OBSERVATIONS"],
        ["21-50 · From a candidate to a review proposal", "LAYOUT-341", "AGES-CASE", "REPORT-CLDB"],
    ])



def lifecycle_epochs(root, add, link, article, routes):
    """Derive the programme graph from the phase register and its decision rows."""
    import re
    path = 'docs/Lifecycle_Epochs.md'
    article('PHASES', 'AMPEL360 · Lifecycle phases by epoch',
            'Trace early maintenance and publications through first flight, each delivery and subsequent service.',
            path, shortcut='Lifecycle phases')
    link('AMPEL360', 'PHASES', 'organises its work in')
    link('PHASES', 'APLM', 'illustrates')
    text = (root / path).read_text(encoding='utf-8')
    headings, matrix = text.split('## Decisions and exchanges\n', 1)
    epochs = re.split(r'^## (E[1-4]) · ([^\n]+)\n', headings, flags=re.M)
    if epochs[1::3] != ['E1', 'E2', 'E3', 'E4']:
        raise ValueError('Incomplete epoch register')
    for epoch, title, section in zip(epochs[1::3], epochs[2::3], epochs[3::3], strict=True):
        parts = re.split(r'^### (LC-[A-Z]) · ([^\n]+)\n', section, flags=re.M)
        summary, body = parts[0].strip().split('\n\n', 1)
        add(epoch, 'epoch', f'{epoch} · {title}', summary, body, path)
        link('PHASES', epoch, 'groups work in')
        if not parts[1:]:
            raise ValueError('Empty epoch ' + epoch)
        for phase, name, detail in zip(parts[1::3], parts[2::3], parts[3::3], strict=True):
            add(phase, 'phase', f'{phase} · {name}', f'{epoch} · {title}', detail.strip(), path)
            link(epoch, phase, 'includes')
    for a, b in re.findall(r'^\| (LC-[A-Z]) → (LC-[A-Z]) \|', matrix, re.M):
        link(a, b, 'provides evidence for')
    routes.extend([
        ['AMPEL360 · From definition to service', 'PHASES', 'E1', 'LC-C', 'LC-D', 'LC-E', 'LC-F', 'E2', 'LC-J', 'LC-K', 'E3'],
        ['AMPEL360 · From retirement to a possible installation', 'PHASES', 'E4', 'LC-O', 'LC-P', 'LC-K', 'E3'],
    ])
