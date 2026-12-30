"""Build the offline English X21 NHA viewer from retained project evidence."""
from hashlib import sha256
from html import escape as h
from html.parser import HTMLParser
import json
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "output"

def load(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))

def check(condition, message):
    if not condition:
        raise ValueError(message)

summary = load(OUT / "summary.json")
index = load(OUT / "csdb/index.json")
events = [json.loads(row) for row in (OUT / "events.jsonl").read_text(encoding="utf-8-sig").splitlines()]
evt = {x["id"]: x for x in events}
cases = {(x["series"], x["stack"]): x for x in summary["cases"]}
req = load(ROOT / "sources/comfort_requirement.json")
cabs = {k: load(ROOT / ("sources/cabin_" + k + ".json")) for k in ("STD", "CUSTOM")}
rx = summary["reactivation"][0]
freq = req["required_hz"]
old = cases["STD", "STACK-L"]
new = cases["CUSTOM", "STACK-L"]
diff = cases["CUSTOM", "STACK-I"]["mass_g"] - new["mass_g"]
check(summary["simulated"] and not summary["release"] and not index["release"], "draft only")
check(len(events)==len(evt)==summary["events"]==15 and len(cases)==4 and len(cases)*len(freq)==summary["points"], "test population")
check(old["layout"]==new["layout"]==597 and old["verdict"]=="FAIL" and new["verdict"]=="PASS", "layout history")
check(rx["original_id"]==old["assessment"] and rx["new_id"]==new["assessment"] and rx["trigger_id"]=="X21-009", "reactivation")
check(len(freq)==31 and old["failed"]==16 and cases["STD","STACK-I"]["outcome"]=="DRAFT"
      and new["outcome"]=="DRAFT" and cases["CUSTOM","STACK-I"]["outcome"]=="RESERVE","selection")
check(all(e["simulation"] and not e["write_back"] and not e["publish"] for e in events), "release flag")
check(set(index["issues"]) == {p.relative_to(OUT/'csdb').as_posix() for p in (OUT/'csdb').rglob("*.XML")}, "CSDB coverage")
for e in events:
    for p in e["parents"]:
        check(p["sha256"] == evt[p["id"]]["sha256"], "parent mismatch")
    for s in e["sources"]:
        check(sha256((ROOT/s["ref"]).read_bytes()).hexdigest()==s["sha256"], s["ref"])
for c in cases.values():
    p = evt[c["assessment"]]["payload"]
    check(all(c[k]==p[k] for k in ("stack","interface","layout","frequency_hz","failed","mass_g","peak_m_s2","margin_m_s2","verdict")), c["assessment"])
    check(abs(req["limit_m_s2"]-c["peak_m_s2"]-c["margin_m_s2"]) < 1e-10,"margin")
    check(sha256((OUT / c["evidence"]).read_bytes()).hexdigest()==p["response"]["sha256"], "response")
for series in ("STD","CUSTOM"):
    msns=cabs[series]["msns"]
    check(all(index["applicable_descriptive_dms"][sn]==index["applicable_descriptive_dms"][msns[0]] for sn in msns), "applicability split")

def fmt(n,d=3,sign=False):
    return format(n, ("+" if sign else "")+"."+str(d)+"f").replace("-","−")

def ref(key):
    return f'<a class="ref" href="#{key}">{key}</a>'

style = """
:root{--ink:#172e3e;--secondary:#425b67;--teal:#08675f;--wash:#e0f1ee;--blue:#255882;--mist:#eaf1f8;--amber:#9a461c;--line:#cbd9dc;--paper:#fbfcfc;--soft:#f0f5f6;--code:#112d3b;--sand:#f9eee2;--gutter:clamp(16px,4vw,48px)}
*{box-sizing:border-box}
body{margin:0;color:var(--ink);background:var(--paper);font:16px/1.53 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;font-variant-numeric:tabular-nums;overflow-wrap:anywhere}
nav,.page{width:100%;max-width:1180px;margin:0 auto;padding-inline:var(--gutter)}
nav{display:flex;flex-wrap:wrap;gap:7px 21px;align-items:center;font-size:.86rem;padding-block:12px}
nav strong{margin-right:auto;letter-spacing:.085em}
nav a{text-decoration:none;font-weight:600;display:inline-block;padding-block:3px}
nav a:hover{text-decoration:underline}
.masthead{position:sticky;inset-block-start:0;background:#fff;border-bottom:1px solid var(--line);z-index:2}
@media screen{
 html,body{height:100%;min-height:0}
 body{display:grid;grid-template-rows:auto minmax(0,1fr);height:100vh;height:100dvh;overflow:hidden}
 main{min-width:0;min-height:0;overflow-y:scroll;overflow-x:hidden;scrollbar-gutter:stable;scrollbar-width:auto;scrollbar-color:#586f79 #e1eaec;overscroll-behavior-y:contain;scroll-padding-top:12px}
 main::-webkit-scrollbar{width:16px}
 main::-webkit-scrollbar-track{background:#e1eaec}
 main::-webkit-scrollbar-thumb{background:#586f79;border:3px solid #e1eaec;border-radius:12px}
 main:focus-visible{outline:2px solid #47847e;outline-offset:-2px}
 .inset{scroll-margin-top:68px}
}
a{color:var(--teal);text-underline-offset:3px;text-decoration-thickness:1px}
a:focus-visible,summary:focus-visible{outline:3px solid #227480;outline-offset:3px}
header{padding:27px 0 25px}h1,h2,h3,p,blockquote,dl,dd{margin:0}h1,h2,h3{line-height:1.16;letter-spacing:-.03em}
h1{font-size:clamp(1.9rem,4.2vw,3.35rem);margin:.23em 0 .3em;font-weight:680;max-width:26em}
h2{font-size:clamp(1.32rem,3vw,1.8rem);margin:.24em 0 .45em}
h3{font-size:1.14rem;margin:18px 0 8px;letter-spacing:-.018em}
p{max-width:82ch}.lead{font-size:clamp(1rem,1.95vw,1.13rem);max-width:89ch;color:var(--secondary)}
.tag{font-size:.72rem;letter-spacing:.11em;font-weight:750;color:var(--teal);text-transform:uppercase}
.muted,small{color:var(--secondary);font-size:.86rem}
.disclaimer{display:flex;align-items:baseline;gap:6px 16px;flex-wrap:wrap;margin-top:12px;background:var(--sand);padding:11px 15px;border-left:3px solid var(--amber);font-size:.88rem;color:#663112}
section{margin-bottom:32px}
.double{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px;margin:17px 0 12px}
.case{border:1px solid var(--line);border-top:3px solid var(--ink);border-radius:5px;background:white;padding:16px 18px;min-width:0}
.case.new{border-top-color:var(--teal)}
.case h3{display:flex;justify-content:space-between;align-items:baseline;gap:5px 15px;flex-wrap:wrap;margin:0 0 4px;font-size:1.15rem;letter-spacing:0}
.case h3 span{font-size:.86rem;font-weight:500;letter-spacing:.035em}
.case p{font-size:.9rem}
.candidate{padding:14px 0 12px;border-bottom:1px solid var(--line)}
.candidate:first-of-type{margin-top:12px;border-top:1px solid var(--line)}
.row{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:5px 9px}
.row + .row{margin-top:6px}
.value{font-size:1.28rem;font-weight:680;letter-spacing:-.02em}
.chip{display:inline-block;font-size:.73rem;font-weight:700;border-radius:4px;padding:3px 7px;background:var(--soft);color:var(--secondary)}
.good{background:var(--wash);color:var(--teal)}.bad{background:var(--sand);color:var(--amber)}
.negative{color:var(--amber)}.positive{color:var(--teal)}
.choice{padding:14px 0 6px}
.choice b{display:block;color:var(--teal)}
.ref,code,.filename,.hash{font-family:ui-monospace,Consolas,monospace;font-size:.81rem;overflow-wrap:anywhere}
summary{cursor:pointer;list-style-position:outside;margin-left:19px;padding:12px 14px 12px 2px}
summary::marker{color:var(--teal)}
details{min-width:0;max-width:100%;border-bottom:1px solid var(--line)}
details[open]>summary{color:var(--teal)}
summary:hover,details:has(.inset:target)>summary{background:var(--wash)}
details:has(.inset:target){outline:2px solid #81b9b1;outline-offset:2px}
.fold{border-top:1px solid var(--line);margin-top:13px}
.inset{margin-left:20px;padding:0 0 14px}
.steps{padding-left:0;list-style:none;border-top:1px solid var(--line);margin:14px 0}
.steps li{display:grid;grid-template-columns:105px 164px minmax(0,1fr);padding:12px 0;gap:2px 16px;border-bottom:1px solid var(--line);font-size:.94rem}
.steps li b{font-weight:650}
.note{background:var(--wash);padding:13px 15px;font-size:.92rem;margin:10px 0 15px;max-width:none}
.fileTitle{font-weight:660;margin-right:11px;overflow-wrap:anywhere}
.filename,.hash{display:block;color:var(--secondary);margin-bottom:8px;font-size:.78rem}
pre{margin:10px 0 0;white-space:pre-wrap;overflow-wrap:anywhere;word-break:break-word;background:var(--code);color:#e6f4f4;border-radius:4px;padding:14px 15px;font:13px/1.52 ui-monospace,Consolas,monospace;tab-size:2}
.txt{font-size:.92rem;margin:9px 0}
.shortcut{display:flex;flex-wrap:wrap;align-items:center;gap:6px 14px;margin-top:11px;font-size:.87rem}
.dm h4{margin:10px 0 3px}
.dm p{font-size:.9rem}.dm .inset{padding-right:10px}
footer{padding:20px 0 35px;border-top:1px solid var(--line);display:flex;gap:8px 18px;flex-wrap:wrap;justify-content:space-between;color:var(--secondary);font-size:.83rem}
.path{display:flex;flex-direction:column;border-top-color:var(--accent);--accent:var(--teal);--tint:var(--wash)}
.path.different{--accent:var(--blue);--tint:var(--mist)}
.path h3{font-size:1.22rem}
.path .tag{color:var(--accent)}
.path .context{color:var(--secondary);padding-block:3px 10px}
.provenance{font-size:.75rem!important}.negative-test{margin-top:7px}.negative-test .inset{font-size:.93rem}
.relation{border-block-start:1px solid var(--line);padding-block:12px;display:grid;grid-template-columns: minmax(0, .9fr) minmax(0,1fr);gap:7px;align-items:baseline}
.relation dt,.relation dd{min-width:0}
.relation code{font-size:.79rem;letter-spacing:-.025em;font-weight:bold;color:var(--accent)}
.relation small,.relation b{display:block}
.relation small{font-size:.81rem;margin-top:3px}
.relation dd{font-size:.91rem;line-height:1.35}
.quote{padding:13px 15px;background:var(--tint);border-inline-start:3px solid var(--accent);flex-grow:1;display:flex;flex-direction:column;gap:5px}
.quote blockquote{font-size:1rem;line-height:1.46}
.quote .tag{font-size:.66rem}
.path .shortcut a{font-weight:600;color:var(--accent);font-size:.84rem;padding:5px 0}
.path .shortcut a.first{background:var(--accent);color:white;border-radius:4px;padding-inline:11px;text-decoration:none}
.path .shortcut a.first:hover{text-decoration:underline}
@media(max-width:820px){
 .double{grid-template-columns:1fr}
 .steps li{grid-template-columns:85px 1fr}.steps li span{grid-column:1/-1}
 .case{padding:14px}nav{gap:4px 14px;font-size:.79rem;padding-block:7px}
 nav strong{flex-basis:100%}.inset{margin-left:7px}.filename{font-size:.74rem}
 .row{align-items:center}header{padding-top:22px}
}
@media(max-width:450px){
 .relation{grid-template-columns:1fr;gap:1px}
 .relation dt small{display:none}.relation dt .provenance{display:block}
 .relation dd small{display:block}
 .path .shortcut{gap:6px 10px}
 nav strong{display:none}
}
@media(max-height:350px){nav strong{display:none}nav{padding-block:2px}}
@media print{
 body{font-size:10pt;background:white}main{padding:0}.masthead,.shortcut,footer a{display:none}
 header{padding-top:0}h1{font-size:25pt}.double{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
 .case,.steps li,.quote{break-inside:avoid}
 .page{padding-inline:0}.relation{grid-template-columns:1fr}
 pre{background:white;color:var(--ink);max-height:none;overflow:visible;font-size:7.5pt}
 a{color:inherit;text-decoration:none}.tag{color:var(--ink)}
}
"""
def path_panel(series):
    """Select by series, then verify both independent relation endpoints against the draft."""
    draft=next(e for e in events if e['series']==series and e['kind']=='DRAFT_REQUEST')
    ack=next(e for e in events if e['series']==series and e['kind']=='RECEIPT')
    check(ack['payload']['request']==draft['id'],'unmatched receipt')
    path=draft['payload']['load_path']
    subject,nha,receiver=(path[k] for k in ('subject','nha','receiver'))
    def uid(record):
        return tuple(record[k] for k in ('id','revision','occurrence'))
    same=uid(nha)==uid(receiver)
    catalog=load(ROOT/'sources'/f'catalog_{series}.json')
    check(path['rule']=='SAT-X21-NHA-001', 'different rule')
    for fname,rel,node in [('plm','PART_OF',nha),('stress','TRANSFERS_LOAD_TO',receiver)]:
        evidence=load(ROOT/'sources'/f'{fname}_{series}.json')
        check(evidence['relation']==rel and evidence['id']==path[rel.lower()],'source mismatch')
        check(evidence['scope']==catalog['scope'] and evidence['scope']['msns']==draft['msns'], 'different scope')
        check(subject in catalog['nodes'] and node in catalog['nodes'], 'unknown occurrence')
        check(uid(evidence['subject'])==uid(subject) and list(map(uid,evidence['targets']))==[uid(node)], 'unresolved evidence')
    check(same==(series=='STD') and path['mode']==('NHA' if same else 'NAMED_RECEIVER'), 'wrong relation mode')
    msns=cabs[series]['msns']
    check(draft['msns']==msns==ack['msns'],'effectivity mismatch')
    rec=next(m for m in index['series'] if m['SerialNo']==msns[0])
    check(rec['mountCode']==draft['payload']['support']==subject['id'],'support mismatch')
    current=next(name for name in index['applicable_descriptive_dms'][msns[0]] if '-21-50-' in name)
    csdb_key='current/'+current
    check('_000-02_' in current,'wrong work version')
    check(any(el['ref']=='csdb/'+csdb_key and el['sha256']==index['issues'][csdb_key]
              for el in ack['payload']['created']), 'receipt does not bind XML')
    xml=ET.parse(OUT/'csdb'/csdb_key)
    paragraphs=[''.join(p.itertext()) for p in xml.findall('.//levelledPara/para')]
    sentences=path['sentences']
    check(sentences and all(s in paragraphs for s in sentences),'draft wording drift')
    check(any('NHA' in s for s in sentences)==same,'NHA leakage')
    check('primary structure' not in ' '.join(paragraphs).casefold(),'unsubstantiated classification')
    variant=current.split('-')[2]
    def relation(pred,question,obj):
        return f"""<div class="relation"><dt><code>{pred}</code><small>{question}</small><small class="provenance">{h(path[pred.lower()])}</small></dt>
        <dd><b lang="en">{h(obj['name'])}</b>
        <small>{h(obj['id'])} · rev. {h(str(obj['revision']))}<br>Occurrence {h(str(obj['occurrence']))}</small></dd></div>"""
    title="The NHA receives the loads" if same else "The crossbeam receives the loads"
    decision="Use NHA" if same else "Name the load receiver"
    return f"""<article class="case path{'' if same else ' different'}">
    <div class="tag">Case {variant} &nbsp; / &nbsp; {series} &nbsp; · &nbsp; MSN {' · '.join(msns)}</div>
    <h3>{title}</h3>
    <p class="context">Support <b>{h(subject['id'])}</b> · rev. {h(str(subject['revision']))} · occurrence {h(str(subject['occurrence']))}</p>
    <dl>{relation('PART_OF','What is the next higher assembly?',nha)}
    {relation('TRANSFERS_LOAD_TO','What receives the loads?',receiver)}</dl>
    <div class="quote"><div class="tag">DM 21-50 &nbsp; / &nbsp; {decision}</div>
    <blockquote lang="en">{h(' '.join(sentences))}</blockquote></div>
    <div class="shortcut">
    <a class="first" href="#dm-{variant}">Open XML {variant}</a>
    <a href="#{draft['id']}">Request {draft['id']}</a>
    <a href="#{ack['id']}">Receipt {ack['id']}</a></div>
    </article>"""


def control():
    """Display the rejected test only when the two independent reports agree."""
    proof=ROOT/'checks'/'dm_mutations.json'
    structural=ROOT/'checks'/'false_nha_issue6.json'
    if not proof.exists() or not structural.exists():
        return ''
    rejected=load(proof)['false_nha']
    screen=load(structural)
    check(screen['screen']=='PASS' and screen['counts']['xsd_valid']==1, 'unexpected XSD result')
    check(len(screen['documents'])==1 and screen['documents'][0]['sha256']==rejected['sha256'], 'mutation not verified')
    check(rejected['semantic_audit']=='REJECTED' and rejected['sha256'] not in index['issues'].values(), 'test mixed into CSDB')
    draft=next(e for e in events if e['series']=='CUSTOM' and e['kind']=='DRAFT_REQUEST')
    sentence=draft['payload']['load_path']['sentences'][0]
    current=(OUT/'csdb'/'current'/rejected['file']).read_bytes()
    check(current.count(sentence.encode())==1 and sha256(current.replace(sentence.encode(), rejected['sentence'].encode())).hexdigest()==rejected['sha256'], 'negative control mismatch')
    return f"""<details class="negative-test"><summary><b>Negative control</b> · Can incorrect wording pass XML validation?</summary>
    <div class="inset">
    <p>In a test copy of the CUSTOM module we replaced the reference to the floor crossbeam with a reference to the next higher assembly.</p>
    <p class="txt"><b class="negative">Rejected sentence</b> &nbsp; <q lang="en">{h(rejected['sentence'])}</q></p>
    <p>The copy passes XSD validation and the structural checks applied from the default BREX. The S-ATLAS semantic check rejects it because the cabin floor crossbeam receives the loads. The test copy stays outside the CSDB.</p>
    <p class="txt"><a href="#dm-B">Read the correct statement in module B</a></p>
    </div></details>"""

def series_panel(key):
    ci=cabs[key]
    selection=next(c for c in summary['cases'] if c['series']==key and c['outcome']=='DRAFT')
    customer=key=='CUSTOM'
    members=[m for m in index['series'] if m['series']==key]
    chosen=members[0]
    check(all(row["part_number"]==chosen["part_number"] for row in members),"mixed part")
    html=f"""<article class="case{' new' if customer else ''}">
    <h3>{key} <span>MSN {' · '.join(ci['msns'])}</span></h3>
    <p class="muted">{ci["profile"]["id"]} · Floor damping {ci["profile"]["floor_c_Ns_m"]:,.0f} N·s/m</p>"""
    for group in ('STACK-L','STACK-I'):
        c=cases[key,group]
        status,meaning={'DRAFT':('good','Draft'),'RESERVE':('','Reserve'),'REJECTED':('bad','Rejected')}[c['outcome']]
        sign="negative" if c['margin_m_s2']<0 else "positive"
        html+=f"""<div class="candidate">
        <div class="row"><strong>{group} · {c['layout']}</strong><span class="chip {status}">{meaning}</span></div>
        <div class="row"><span><span class="value">{fmt(c['peak_m_s2'],4)}</span> m/s² <small>at {c['frequency_hz']} Hz</small></span><strong class="{sign}">{c["verdict"]}</strong></div>
        <div class="row muted"><span>Margin {fmt(c['margin_m_s2'],4,True)} m/s²</span><span>{c['failed']}/{len(freq)} above limit</span></div>
        <div class="row muted"><span>Bracket mass {fmt(c['mass_g'])} g</span>{ref(c['assessment'])}</div>
        </div>"""
    html+=f"""<p class="choice"><b>{chosen['part_number']} · {chosen['mountCode']}</b>
    {'Both options meet the limit. The lighter bracket is selected.' if customer else 'Only STACK-I meets the limit at every point assessed.'}</p>
    <div class="shortcut"><a href="#xml-{key}">{key} drafts</a><a href="#{selection['receipt']}">Receipt {selection['receipt']}</a></div>
    </article>"""
    return html

def event_detail(e):
    name={'CHANGE':'Change request','ASSESSMENT':'Assessment '+e['payload'].get('stack',''),
        'DISPOSITION':'Simulated disposition','REVIEW':'Review proposal','REACTIVATION':'Reactivation of STACK-L',
        'DRAFT_REQUEST':'Draft request','RECEIPT':'Draft receipt'}[e['kind']]
    parents=" · ".join(ref(p["id"]) for p in e['parents']) or "Origin of request"
    return f"""<details><summary><span class="fileTitle">{e['id']} &nbsp; {h(name)}</span>
    <span class="muted">{h(e['sender'])} → {h(e['receiver'])}</span></summary>
    <div class="inset" id="{e['id']}"><p class="txt">Preceding events &nbsp; {parents}</p>
    <pre tabindex="0" aria-label="Event {e['id']} in JSON" data-event="{e['id']}">{h(json.dumps(e,indent=2,ensure_ascii=False),quote=False)}</pre></div></details>"""

xml_by_name={}
def document(key,display,subtitle,anchor=None):
    check(key not in xml_by_name, "duplicate XML")
    raw=(OUT/'csdb'/key).read_bytes()
    check(sha256(raw).hexdigest()==index['issues'][key],"XML digest")
    xml_by_name[key]=raw.decode('utf-8')
    tree=ET.fromstring(raw)
    issue=tree.find('.//issueInfo').attrib
    version=issue['issueNumber']+'-'+issue['inWork']
    check(tree.find('.//unverified') is not None, 'draft status')
    text=''
    for p in tree.findall('.//levelledPara'):
        text+='<h4 lang="en">'+h(p.findtext('title'))+'</h4>'+''.join('<p lang="en">'+h(''.join(pa.itertext()))+'</p>' for pa in p.findall('para'))
    detail_id=f' id="{anchor}"' if anchor else ''
    return f"""<details class="dm"><summary><span class="fileTitle">{h(display)}</span>
    <span class="muted">{h(subtitle)} · {version}</span></summary>
    <div class="inset"{detail_id}><span class="filename">{h(key)}</span><span class="hash">SHA-256 · {index['issues'][key]}</span>
    {text}<pre tabindex="0" data-xml="{h(key)}" aria-label="XML source for {h(display)}">{h(xml_by_name[key],quote=False)}</pre>
    </div></details>"""

def by_series(key):
    items=index['applicable_descriptive_dms'][cabs[key]['msns'][0]]
    ref0=next(i for i in items if '-21-20-' in i)
    check(index['issues']['current/'+ref0]==index['unchanged_21_20'] and len(items)==3, key)
    title=f"""<h3 id="xml-{key}">{key} · MSN {' · '.join(cabs[key]['msns'])}</h3>
    <div class="fold">"""
    for sns,string in [('21-50','Cooling pack support'),('21-90','Integrated system')]:
        file=next(f for f in items if '-'+sns+'-' in f)
        variant=file.split('-')[2]
        title+=document('current/'+file,sns+' · '+string,'Variant '+variant,
                        'dm-'+variant if sns=='21-50' else None)
    return title+'</div>'

def auxiliary():
    result=''
    for where,code,label,info in [
        ('current','-21-20-','21-20 · Air distribution','Common to both series'),
        ('current','-00WA-','ACT · Applicability attributes','Common table'),
        ('current','-00PA-','PCT · Product configurations','Five serial numbers'),
        ('history','-00PA-','PCT · Product configurations','STD series history'),
        ('history','-A-21-50-','21-50 · Cooling pack support','Previous draft A · STD'),
        ('history','-B-21-50-','21-50 · Cooling pack support','Previous draft B · CUSTOM')]:
        key=next(k for k in index['issues'] if k.startswith(where+'/') and code in k)
        result+=document(key,label,info)
    return '<h3>Common modules and previous versions</h3><div class="fold">'+result+'</div>'

parts=[f"""<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<title>S-ATLAS X21 · From the cooling pack support to Data Module 21-50</title>
<style>{style}</style></head>
<body><div class="masthead"><nav aria-label="Sections">
<strong>S-ATLAS &nbsp; / &nbsp; X21</strong>
<a href="#inizio">Home</a><a href="#nha">NHA</a><a href="#serie">Comfort</a><a href="#cldb">CLDB</a><a href="#csdb">S1000D XML</a><a href="#eventi">Events</a>
</nav></div>
<main tabindex="0" aria-label="Scrollable report"><div class="page">
<header id="inizio"><div class="tag">AMPEL360 &nbsp; / &nbsp; SNS 21-50 &nbsp; · &nbsp; Synthetic study &nbsp; · &nbsp; Unreleased drafts</div>
<h1>What receives the cooling pack loads?</h1>
<p class="lead">To draft the bracket Data Module (DM), S-ATLAS compares the support’s <b>next higher assembly (NHA)</b> with the component that receives the loads. The DM may name the NHA as the load receiver only if both sources identify the same installed item.</p>
</header>
<section id="nha"><div class="tag">01 &nbsp; / &nbsp; S-ATLAS rule &nbsp; · &nbsp; SAT-X21-NHA-001</div>
<h2>Two relationships for the same support</h2>
<p>The PLM bill of materials identifies the next higher assembly. The load analysis identifies the component that directly receives the loads. For each series, the rule compares the identifier, revision and occurrence within the same configuration. The quotations come from the XML modules.</p>
<div class="double">{path_panel('STD')}{path_panel('CUSTOM')}</div>
<div class="disclaimer"><strong>HOLD &nbsp;·&nbsp; Draft on hold</strong><span>Engineering must resolve any missing, ambiguous or inconsistent data. Neither relationship alone establishes that an item is part of the primary structure.</span></div>
{control()}
</section>
<section id="serie"><div class="tag">02 &nbsp; / &nbsp; Engineering</div>
<h2>Comfort determines which options qualify</h2>
<p>Bracket 597 exceeds the limit at {old['failed']} of the {len(freq)} points on the STD series. Greater floor damping on the CUSTOM series allows the same bracket to meet the unchanged requirement. Selecting the support and drafting the DM are separate decisions.</p>
<p>The cabin floor limit is <b>{fmt(req['limit_m_s2'])} m/s² RMS</b>. The check uses the highest unweighted vertical RMS acceleration, including the allowance, across {len(freq)} tones from {min(freq)} to {max(freq)} Hz. The margin equals the limit minus that peak.</p>
<div class="double">{series_panel('STD')}{series_panel('CUSTOM')}</div>
<p class="muted">{req['id']} · rev. {req['revision']} &nbsp; / &nbsp; {req['sensor']} &nbsp; / &nbsp; Excitation force of {fmt(req['force_rms_N'],0)} N RMS with a {fmt(req['amplitude_allowance_fraction']*100,0)}% allowance. The check covers one measurement point and a single metric. CAB-ISO identifies the simulated interface.</p>
</section>
<section id="cldb"><div class="tag">03 &nbsp; / &nbsp; AGES and the Common Latent Database</div>
<h2>What evidence prompted a review?</h2>
<ol class="steps">
<li>{ref('X21-002')}<b>Rejection</b><span>STACK-L has a margin of {fmt(old['margin_m_s2'],4,True)} m/s² with CAB-STD. Disposition {ref('X21-005')} selects STACK-I for the STD draft.</span></li>
<li>{ref('X21-008')}<b>New interface</b><span>Request CR-002 covers aircraft 004 and 005. CAB-ISO increases floor damping. Both alternatives remain unchanged.</span></li>
<li>{ref(rx['trigger_id'])}<b>Reactivation</b><span>The CLDB retrieves the reason for rejecting STACK-L and asks engineering to repeat the calculation. The STD verdict remains valid for the original series.</span></li>
<li>{ref('X21-010')}<b>New result</b><span>With CAB-ISO, the STACK-L margin increases to {fmt(new['margin_m_s2'],4,True)} m/s². STACK-I also passes in {ref('X21-011')}.</span></li>
<li>{ref('X21-013')}<b>Drafting only</b><span>The simulated disposition authorises a CUSTOM draft. Request {ref('X21-014')} links the calculation to modules 21-50 and 21-90.</span></li>
</ol>
<p class="note"><strong>Why select STACK-L?</strong> The rule selects the lightest bracket among the eligible options. Bracket 597 weighs {fmt(diff)} g less than bracket 682. This difference covers the bracket alone. The total mass of the installation still needs to be assessed.</p>
</section>
<section id="csdb"><div class="tag">04 &nbsp; / &nbsp; Common Source Data Base</div>
<h2>S1000D drafts · Issue 6</h2>
<p>Open a module to read its text and full XML. Both 21-50 drafts advance from 000-01 to 000-02. Each aircraft has a pair of 21-50 and 21-90 modules specific to its series and a common 21-20 module.</p>
{by_series('STD')}{by_series('CUSTOM')}{auxiliary()}
<p class="txt muted">{summary['current_xml']} current files and {summary['historical_xml']} previous versions. The SHA-256 hash identifies the exact bytes of the original XML file. The modules reference external BREX rules. The drafts require technical review before release. All configurations and serial numbers are simulated.</p>
</section>
<section id="eventi"><div class="tag">05 &nbsp; / &nbsp; Traceability</div>
<h2>Event log · {summary['events']} events</h2>
<p>Expand a row to inspect the source references, revision and message hashes. ENG.CM denotes configuration management and ENG.VV denotes engineering verification.</p>"""]
for key in ("STD","CUSTOM"):
    parts.append(f'<h3>{key}</h3><div class="fold">')
    parts.extend(event_detail(e) for e in events if e['series']==key)
    parts.append('</div>')
parts.append(f"""</section><footer><span>{h(summary['contract'])} &nbsp; · &nbsp; {summary['points']} calculation points &nbsp; · &nbsp; Demonstration only</span>
<a href="#inizio">Back to top ↑</a></footer></div></main></body></html>""")
class Verify(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids, self.refs, self.xml, self.raw, self.stack=set(),set(),{},{},[]
        self.capture=None
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        check(tag not in {'script','link','iframe','img','object'} and 'src' not in a, 'external content')
        if tag not in ('meta','br'): self.stack.append(tag)
        if 'id' in a:
            check(a['id'] not in self.ids,'duplicate id')
            self.ids.add(a['id'])
        if 'href' in a:
            check(a['href'].startswith('#'),a['href'])
            self.refs.add(a['href'][1:])
        if tag=='pre': self.capture=(a,[])
    def handle_data(self,data):
        if self.capture: self.capture[1].append(data)
    def handle_endtag(self,tag):
        check(self.stack.pop()==tag,'bad close '+tag)
        if tag=='pre':
            a,data=self.capture
            if 'data-xml' in a:self.xml[a['data-xml']]=''.join(data)
            else:self.raw[a['data-event']]=json.loads(''.join(data))
            self.capture=None

html='\n'.join(parts)+'\n'
parser=Verify()
parser.feed(html)
parser.close()
check(not parser.stack and parser.refs <= parser.ids, 'missing internal target')
check(parser.xml==xml_by_name and len(parser.xml)==len(index['issues'])==10, 'XML integrity')
check(parser.raw==evt, 'event integrity')
check(not any(char in html for char in ('\ufffd','\u00c3','\u00c2','\u00e2\u20ac')), 'encoding')
file=ROOT/'X21_NHA.html'
file.write_bytes(html.encode('utf-8'))
check(file.read_bytes().decode('utf-8')==html,'output encoding')
print(f"{file.name}: {file.stat().st_size} bytes, {len(parser.xml)} original XML payloads, {len(parser.raw)} events, {len(parser.refs)} link targets. Passed.")



