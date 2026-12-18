"""Build a read-only offline view of the evaluator's recorded results."""
import json


def render(report: dict) -> str:
    """Keep the original data separate from executable code and markup."""
    data = json.dumps(report, ensure_ascii=True, separators=(",", ":"), allow_nan=False)
    data = data.replace("<", r"\u003c").replace(">", r"\u003e").replace("&", r"\u0026")
    return _PAGE.replace("__REPORT__", data)


_PAGE = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<title>AMPEL360 · Cooling pack bracket · L-BREX decision explorer · S-ATLAS WD07</title>
<style>
:root {
  color-scheme:light; --ink:#142d40; --muted:#4b6170; --line:#d5dfe2; --paper:#f3f6f7;
  --ocean:#005f70; --wash:#e7f4f6; --navy:#112c3c; --accent:#1b9a91;
  --mono:ui-monospace,Consolas,"Liberation Mono",monospace;
}
*{box-sizing:border-box;min-width:0}
body{margin:0;color:var(--ink);background:var(--paper);font:15px/1.48 "Segoe UI",Arial,sans-serif;overflow-wrap:anywhere}
button,input,select{font:inherit;color:inherit}
button,summary,select{cursor:pointer}
button{background:none;border:0;text-align:left;padding:0}
button:hover{color:var(--ocean)}
button:focus-visible,summary:focus-visible,input:focus-visible,select:focus-visible,a:focus-visible{outline:3px solid #d78020;outline-offset:-3px}
h1,h2,h3,p,dl,dd{margin:0}
code,.mono{font:normal 13px/1.5 var(--mono);font-variant-numeric:tabular-nums}
.wrap{width:min(1360px,95vw);margin:auto}
.bar,.row{display:flex;align-items:center;justify-content:space-between;gap:12px}
.row{flex-wrap:wrap}
header{background:var(--navy);color:white}
.bar{min-height:45px;padding:6px 0}
.brand{display:flex;align-items:center;gap:10px;font-size:15px;font-weight:700;letter-spacing:.065em}
.brand svg{width:26px;height:26px}
.brand small{font-weight:500;letter-spacing:.03em;font-size:13px;border-left:1px solid #80939f;padding-left:12px;color:#dcf4f5}
.bar .edition{font:13px var(--mono);color:#e0e8ed}
.intro{padding:15px 0 12px}
.kicker{font-size:11px;font-weight:700;letter-spacing:.115em;text-transform:uppercase;color:var(--ocean)}
h1{font-size:clamp(25px,3vw,34px);line-height:1.2;letter-spacing:-.03em;margin:4px 0 6px}
.intro p,.note,.muted{color:var(--muted)}
.intro p{font-size:14px}
.chip{display:inline-block;background:#e8eef2;color:#304c60;border-radius:4px;font:700 12px/1.4 var(--mono);letter-spacing:.02em;padding:3px 8px;white-space:nowrap}
.PASS{background:#d9f4e8;color:#006349}
.HOLD{background:#ffedc4;color:#804305}
.BLOCK{background:#ffe5e1;color:#992d26}
.jump{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:8px;margin-bottom:14px}
.jump button{border:1px solid var(--line);border-radius:8px;background:white;padding:9px 10px;display:grid;grid-template-columns:1fr auto;align-items:center;gap:4px 2px}
.jump button:hover,.jump button[aria-current=true]{border-color:var(--ocean);background:var(--wash)}
.jump strong{grid-column:1/3;font-size:14px;font-weight:650}
.jump .mono{font-size:12px;color:var(--muted)}
.jump .chip{grid-row:2;grid-column:2;font-size:11px;padding:2px 6px}
.workspace{display:grid;grid-template-columns:minmax(324px,28%) minmax(0,1fr);align-items:start;gap:18px}
.panel{background:white;border:1px solid var(--line);border-radius:10px}
aside{overflow:hidden;position:sticky;top:10px}
.modes{display:flex;padding:5px;background:#e5ecee;gap:4px}
.modes button{flex:1;padding:8px 1px;text-align:center;border-radius:6px;color:var(--muted);font-size:13px;font-weight:600}
.modes button[aria-pressed=true]{color:white;background:var(--navy)}
.modes span{font:12px var(--mono);margin-left:4px}
.searchbox{padding:14px 13px 10px}
.searchline{display:flex;gap:6px}
input,select{border:1px solid #b5c6cd;border-radius:5px;background:#fff;padding:8px;font-size:14px}
input{flex:1;width:100%}
.smallbtn{color:var(--ocean);font-size:13px;font-weight:600;padding:6px 3px}
.smallbtn:hover{text-decoration:underline}
.searchbox .row{margin-top:5px;gap:3px}
#count{font-size:12px;color:var(--muted)}
#events{overflow:auto;max-height:clamp(285px,calc(100vh - 220px),740px);border-top:1px solid var(--line);scrollbar-width:thin}
#events button{display:block;width:100%;padding:12px 14px;border-bottom:1px solid #e1e9ec}
#events button:last-child{border-bottom:0}
#events button:hover{background:#f3f9fa}
#events button[aria-current=true]{background:var(--wash);box-shadow:inset 4px 0 var(--ocean)}
#events .mono{font-weight:600;font-size:12px;color:var(--ocean)}
#events .name{display:block;font-weight:600;line-height:1.3;margin:4px 0}
#events small{color:var(--muted);font-size:12px}
.empty{padding:16px;color:var(--muted);font-size:14px}
article{padding:clamp(15px,1.8vw,25px);scroll-margin-top:9px}
#selected{font-weight:bold;font-family:var(--mono)}
.route{display:flex;align-items:center;gap:8px;flex-wrap:wrap;color:var(--muted);font-size:13px}
.route span{border-left:1px solid #c9d6db;padding-left:8px}
h2{font-size:clamp(21px,2.4vw,27px);line-height:1.25;letter-spacing:-.025em;margin:8px 0}
h3{font-size:17px}
.comparison{display:grid;grid-template-columns:1fr 1.45fr;border:1px solid var(--line);border-radius:8px;overflow:hidden;margin:13px 0}
.comparison>div{padding:12px 14px}
.comparison>div+div{background:#f6fafb;border-left:1px solid var(--line)}
.comparison .chip{font-size:15px;margin:6px 0}
.comparison p,.note{font-size:13px;line-height:1.5}
.counter{color:#5d367d;background:#f4ecfc;border-radius:6px;margin-top:12px;padding:10px 12px;font-size:14px}
.counter .smallbtn{margin-top:5px;color:#522771;text-decoration:underline}
.counter details{background:white;color:var(--ink);margin:7px 0 2px}
.counter dl{margin:0}
.actions{margin:0 0 20px}
.actions ul{padding-left:19px;margin:5px 0}
.actions li{margin-bottom:3px}
.checkhead{margin:17px 0 9px}
details{border:1px solid var(--line);border-radius:7px;overflow:hidden;margin:8px 0}
summary{list-style:none;padding:12px 14px;display:flex;align-items:center;gap:10px;font-weight:600}
summary::-webkit-details-marker{display:none}
summary::after{content:"+";margin-left:auto;font:18px var(--mono);color:var(--ocean)}
details[open]>summary::after{content:"−"}
summary:hover{background:#f2f8f9}
.rule .mono{font-weight:600;color:var(--ocean);flex-shrink:0}
.rule .chip{min-width:58px;text-align:center}
.inside{padding:12px 14px 14px;border-top:1px solid #e4ecee}
.observed{display:grid;grid-template-columns:minmax(115px,32%) 1fr;margin-top:10px;font-size:13px;border-bottom:1px solid var(--line)}
dt,dd{padding:7px 8px;border-top:1px solid var(--line)}
dt{background:#f2f6f7;color:#385463}
dd{white-space:pre-wrap;font:13px/1.5 var(--mono)}
.references{margin-top:11px;display:flex;gap:5px;flex-wrap:wrap;align-items:center;font-size:12px;color:var(--muted)}
.references code{background:#eef3f6;border-radius:4px;padding:2px 6px}
.tracehead{margin:22px 0 9px}
pre{white-space:pre-wrap;overflow-wrap:anywhere;font:13px/1.5 var(--mono);margin:0}
footer{padding:18px 0 26px;color:var(--muted);font-size:13px}
[hidden]{display:none!important}
.WITHIN{background:#d9f4e8;color:#006349}
.OUTSIDE{background:#f3e8fa;color:#662b84}
.UNASSESSED{background:#fff1d2;color:#85480f}
#numeric{border:1px solid #b2d8de;background:#f8fcfc;border-radius:8px;margin:12px 0;padding:13px 14px}
#numeric .note{margin-top:7px}
.quantity{margin:11px 0 4px;padding-top:10px;border-top:1px solid #d5e6e9}
.quantity strong{font-family:var(--mono);font-size:13px}
.measurements{margin-top:7px;display:grid;grid-template-columns:1fr 1.4fr 1fr;gap:8px}
.measurements>div{background:white;border:1px solid #dce7ea;border-radius:6px;padding:9px 11px}
.measurements dt,.measurements dd{background:transparent;padding:0;border:0}
.measurements dt{font-size:12px;color:var(--muted)}
.measurements dd{margin-top:2px;font:600 clamp(14px,1.2vw,17px)/1.4 var(--mono);color:var(--ink)}
.measurements dd small{color:var(--muted);font:13px var(--mono)}
.measurements .margin{color:var(--ocean)}
.measurements .margin.OUTSIDE{color:#662b84}
.issues{border-left:3px solid #d9a14d;background:#fff9ef;padding:8px 10px;margin:6px 0;font-size:13px}
.issues strong{font-weight:600}
.inspect{margin:9px 0 2px;font-size:13px;color:var(--muted)}
.inspect code{display:block;color:var(--ink)}
#events .statepair{display:flex;flex-wrap:wrap;gap:4px}
#events .statepair .chip{font-size:11px;padding:2px 5px}
@media(max-width:1140px){
  .jump{grid-template-columns:repeat(3,minmax(0,1fr))}
  .jump button{padding:8px 10px;grid-template-columns:1fr auto}
  .jump .chip{grid-row:1/3;grid-column:2}
  .jump strong{grid-column:1}
}
@media(max-width:1020px){
  .workspace{gap:12px}
  .measurements{grid-template-columns:1fr 1fr}
  .measurements>div:nth-child(2){grid-column:1/3;grid-row:2}
  .comparison{grid-template-columns:1fr 1fr}
  .rule summary{display:grid;grid-template-columns:auto 1fr auto;gap:4px 10px}
  .rule summary strong{grid-row:2;grid-column:1/4;font-weight:600}
}
@media(max-width:805px){
  .workspace{display:block}
  aside{position:static;margin-bottom:13px}
  #events{max-height:177px}
  #events button{padding:8px 12px}
  #events .name{font-size:14px}
  .searchbox{padding:9px 11px 5px}
  .intro{padding:15px 0 12px}
  .jump{gap:6px;margin-bottom:12px}
  .jump .mono{font-size:11px}
  .jump strong{font-size:14px}
}
@media(max-width:560px){
  .wrap{width:calc(100% - 24px)}
  .bar .edition,.brand small{font-size:11px}
  .brand{gap:6px;font-size:13px}
  .brand svg{width:21px;height:21px}
  .brand small{padding-left:6px}
  .intro p{font-size:13px}
  .jump{grid-template-columns:1fr 1fr}
  .jump button{padding:8px}
  .jump .chip{display:none}
  .jump button{display:block}
  .jump .mono{display:block;font-size:10px}
  .jump strong{font-size:13px}
  .modes{gap:1px}
  .modes button{font-size:12px}
  .modes span{font-size:11px;margin-left:3px}
  .intro{padding:12px 0 10px}
  .bar{flex-wrap:wrap;gap:4px}
  #numeric{padding:10px}
  .measurements>div{padding:8px}
  .measurements dd small{font-size:12px}
  .comparison{grid-template-columns:1fr;margin:12px 0}
  .comparison>div{padding:11px}
  .comparison>div+div{border:0;border-top:1px solid var(--line)}
  .comparison .chip{font-size:13px}
  .comparison .kicker{display:inline-block;margin-right:8px}
  .observed{grid-template-columns:1fr}
  dt,dd{padding:6px}
  .inside,summary{padding:10px}
  .inside{font-size:14px}
  input,select{font-size:16px}
  #count{font-size:11px}
}
@media print{
  aside,.jump,.smallbtn{display:none}
  header{color:var(--ink);background:white}
  .workspace{display:block}
  .panel{border:0}
  article{padding:0}
  details{break-inside:avoid}
}
</style>
</head>
<body>
<header>
 <div class="wrap bar">
  <div class="brand">
   <svg viewBox="0 0 28 28" aria-hidden="true" fill="none" stroke="#81e1d7" stroke-width="2.4">
    <path d="M4 23 14 4l10 19M8 16h12M4 23h7l3-6 3 6h7"/>
   </svg>
   S-ATLAS <small>WD07 · L-BREX</small>
  </div>
  <span class="edition">AMPEL360 · 21-50</span>
 </div>
</header>
<main class="wrap">
 <section class="intro">
  <div class="kicker">Lifecycle business rules · Decision explorer</div>
  <h1>Cooling pack bracket</h1>
  <p>Review WD05 receipts, hypothetical changes and quantitative checks. This synthetic study grants no release.</p>
 </section>
 <nav id="focus" class="jump" aria-label="Key handoffs"></nav>
 <div class="workspace">
  <aside class="panel" aria-label="Find a case">
   <div class="modes">
    <button id="history" aria-pressed="true">History<span id="nh"></span></button>
    <button id="scenarios" aria-pressed="false">What if<span id="ns"></span></button>
    <button id="engineering" aria-pressed="false">Quantities<span id="ne"></span></button>
   </div>
   <div class="searchbox">
    <div class="searchline">
     <input id="search" type="search" placeholder="Find event, TCN or rule" aria-label="Search current list" autocomplete="off">
     <select id="filter" aria-label="Filter by WD07 result">
      <option value="">All results</option><option>PASS</option><option>HOLD</option><option>BLOCK</option>
     </select>
    </div>
    <div class="row"><span id="count" aria-live="polite"></span><button class="smallbtn" id="clear">Clear filters</button></div>
   </div>
   <nav id="events" aria-label="Screening records"></nav>
  </aside>
  <article class="panel" id="detail" aria-labelledby="caseTitle" tabindex="-1">
   <div class="row">
    <span class="kicker" id="selected"></span>
    <div class="route"><b id="route"></b><span id="seq"></span></div>
   </div>
   <h2 id="caseTitle" aria-live="polite"></h2>
   <p class="note" id="gate"></p>
   <section id="counter" class="counter" hidden>
    <p id="scenarioNote"></p>
    <button class="smallbtn" id="original">Open the original event →</button>
    <details id="delta"><summary id="deltaTitle"></summary><div id="deltaBody"></div></details>
   </section>
   <div class="comparison">
    <div>
     <div class="kicker" id="receiptLabel">WD05 · Signed receipt</div>
     <span id="historical" class="chip"></span>
     <p id="receiptNote"></p>
    </div>
    <div>
     <div class="kicker" id="screenLabel">WD07 · Rule result</div>
     <span id="result" class="chip"></span>
     <p id="meaning"></p>
    </div>
   </div>
   <section id="numeric" hidden aria-labelledby="measureTitle">
    <div class="row"><h3 id="measureTitle">Quantitative assessment</h3><span class="chip" id="assessment"></span></div>
    <p class="note" id="assessmentNote"></p>
    <div id="quantities"></div>
    <p class="note" id="marginNote">Limits are inclusive. A negative margin indicates a result outside the stated limit.</p>
   </section>
   <section id="actions" class="actions"></section>
   <div class="row checkhead">
    <h3 id="checkTitle">Rule checks</h3>
    <button class="smallbtn" id="expand">Expand all</button>
   </div>
   <section id="checks" aria-labelledby="checkTitle"></section>
   <h3 class="tracehead">Evidence trail</h3>
   <details id="trace"><summary>Package, bindings and digests</summary><div class="inside" id="traceBody"></div></details>
   <details id="facts"><summary>Evaluated facts</summary><div class="inside"><pre id="factBody"></pre></div></details>
   <button id="return" class="smallbtn">Back to case list ↑</button>
  </article>
 </div>
 <footer>Offline snapshot · WD07 results are unsigned. The numbers are predictions or test inputs. Use the independent verifier and separately retained anchor for WD05 evidence. This page performs no cryptographic verification or live decisions.</footer>
</main>
<script id="snapshot" type="application/json">__REPORT__</script>
<script>
"use strict";
const $ = id => document.getElementById(id);
const data = JSON.parse($('snapshot').textContent);
const sections = {history:data.records, scenarios:data.scenarios, engineering:data.engineering};
const all = Object.values(sections).flat();
const byId = new Map(all.map(r => [r.id, r]));
const modeFor = r => data.scenarios.includes(r) ? 'scenarios' : (data.engineering.includes(r) ? 'engineering' : 'history');
const shortlist = [['001','Held delivery'],['002','Correction'],['003','Late retry'],['004','Analysis review'],['015','Part inspection'],['016','Editorial intake']];
const first = byId.get('EVT-2150-001') || data.records[0];
const esc = v => String(v ?? '').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;').replaceAll("'","&#39;");
const statusClass = state => ['PASS','HOLD','BLOCK','WITHIN','OUTSIDE','UNASSESSED'].includes(state) ? state : '';
const chip = v => '<span class="chip '+statusClass(v)+'">'+esc(v)+'</span>';
const format = v => typeof v === 'string' ? v : JSON.stringify(v,null,2);
const text = (id,v) => { $(id).textContent = v; };
const meanings = {
  PASS:'The selected checks passed for the stated use. A separate authority decides release.',
  HOLD:'Withhold the affected input until the evidence is resolved. No physical failure is inferred.',
  BLOCK:'Stop the requested use. Review the reasons and any gaps in evidence below.'
};
let current = first, mode = 'history';
const searchIndex = new Map(all.map(r => [r.id, JSON.stringify(r).toLowerCase()]));
function fields(dict) {
  return '<dl class="observed">'+Object.entries(dict).map(([k,v]) =>
    '<dt>'+esc(k)+'</dt><dd>'+esc(format(v))+'</dd>').join('')+'</dl>';
}
function focusButtons(){
  $('focus').innerHTML = shortlist.map(([suffix,title]) => {
    const r = byId.get('EVT-2150-'+suffix);
    if(!r) return '';
    return '<button data-id="'+esc(r.id)+'" aria-current="'+(r===current)+'"><strong>'+title+
      '</strong><span class="mono">'+esc(r.id)+'</span>'+chip(r.result)+'</button>';
  }).join('');
}
function visibleRows(){
  const rows = sections[mode];
  const q = $('search').value.trim().toLowerCase(), f = $('filter').value;
  return rows.filter(r => (!f || r.result === f) && (!q || searchIndex.get(r.id).includes(q)));
}
function list(autoselect=false){
  const rows = visibleRows();
  if(autoselect && rows.length && !rows.includes(current)){
    current=rows[0]; setHash(false); detail();
  }
  $('detail').hidden = !rows.length;
  for(const name of Object.keys(sections)) $(name).setAttribute('aria-pressed',String(name===mode));
  text('count',rows.length+' of '+sections[mode].length+' '+({history:'receipts · journal order',scenarios:'tests',engineering:'quantitative cases'})[mode]);
  $('events').innerHTML = rows.map(r =>
    '<button data-id="'+esc(r.id)+'" aria-current="'+(r===current)+'"><span class="row"><span class="mono">'+
    esc(r.id)+'</span><span class="statepair">'+chip(r.result)+(mode==='engineering'?chip(r.assessment):'')+'</span></span>'+
    '<span class="name">'+esc(r.label)+'</span><small>'+
    esc(mode==='history' ? 'Entry '+String(r.seq).padStart(2,'0') : (mode==='scenarios'?'Based on ':'')+r.event)+(r.route===r.event?'':' · '+esc(r.route))+'</small></button>'
  ).join('') || '<p class="empty">No matching cases. Clear the filters or choose a different list.</p>';
  const pane=$('events'), item=pane.querySelector('[aria-current=true]');
  if(item){
    const top=item.getBoundingClientRect().top-pane.getBoundingClientRect().top;
    if(top<0 || top+item.offsetHeight>pane.clientHeight) pane.scrollTop+=top;
  }
  focusButtons();
}
function expandLabel(){
  const closed=$('checks').querySelector('details:not([open])');
  text('expand',closed ? 'Expand all' : 'Collapse all');
}
function compare(r){
  $('counter').hidden=mode!=='scenarios';
  if(mode!=='scenarios') return;
  const source=byId.get(r.event);
  text('scenarioNote','Hypothetical test based on '+r.event+'. The signed receipt covers only the original event.');
  $('original').hidden=!source;
  $('original').onclick=()=>select(source,true,true);
  const before=source?.facts || {}, after=r.facts || {};
  const keys=[...new Set([...Object.keys(before),...Object.keys(after)])].sort();
  const changes=keys.filter(k=>format(before[k])!==format(after[k]));
  const values=changes.map(k=>[k,(format(before[k]) ?? '(absent)')+'  →  '+(format(after[k]) ?? '(absent)')]);
  $('delta').hidden=!source || !changes.length;
  $('delta').open=changes.length<=3;
  text('deltaTitle','Changed facts · '+changes.length+' · original → test');
  $('deltaBody').innerHTML=fields(Object.fromEntries(values));
}
function numeric(r){
  const show=mode==='engineering';
  $('numeric').hidden=!show;
  $('quantities').replaceChildren();
  if(!show) return;
  text('assessment',r.assessment);
  $('assessment').className='chip '+statusClass(r.assessment);
  text('assessmentNote',({
    WITHIN:'The recorded value meets the stated limit. No physical test was performed.',
    OUTSIDE:'Keep the adverse result as evidence. Its numerical assessment is separate from the receiving team’s decision to accept the data.',
    UNASSESSED:'No supported comparison is available. Review missing evidence, types and units before drawing a conclusion.'
  })[r.assessment] || 'Retrospective calculation only.');
  const rows=r.checks.flatMap(c=>(c.quantities||[]).map(q=>({rule:c.id,...q})));
  $('marginNote').hidden=!rows.length;
  $('quantities').innerHTML=rows.map(q=>{
    const unit=' <small>'+esc(q.unit)+'</small>';
    const label=q.lower==null?'Upper limit':q.upper==null?'Lower limit':'Inclusive band';
    const bounds=q.lower==null?'≤ '+esc(q.upper):q.upper==null?'≥ '+esc(q.lower):esc(q.lower)+' to '+esc(q.upper);
    const cell=(title,value,cls='')=>'<div><dt>'+esc(title)+'</dt><dd class="'+cls+'">'+value+unit+'</dd></div>';
    return '<div class="quantity"><div class="row"><strong>'+esc(q.field)+'</strong><code>'+esc(q.rule)+'</code></div>'+
      '<dl class="measurements">'+cell('Value',esc(q.value))+cell(label,bounds)+
      cell('Margin',esc(q.margin),'margin '+statusClass(q.state))+'</dl></div>';
  }).join('') || '<p class="note">No computed margin is available for this case.</p>';
}
function diagnostics(c){
  let html='';
  const missing=c.missing||[], invalid=c.invalid||[];
  if(missing.length) html+='<p class="issues"><strong>Missing evidence</strong> · '+missing.map(esc).join(', ')+'</p>';
  if(invalid.length) html+='<p class="issues"><strong>Invalid input</strong> · '+invalid.map(v=>esc(format(v))).join(' · ')+'</p>';
  for(const [name,items] of [['Failed predicates',c.failed],['Not evaluated',c.unassessed]]){
    if(items?.length) html+='<div class="inspect">'+name+items.map(p=>'<code>'+esc(JSON.stringify(p))+'</code>').join('')+'</div>';
  }
  return html;
}
function detail(){
  const r=current;
  const numericCase=mode==='engineering', signed=r.historical!=='N/A';
  text('selected',r.id); text('route',r.route); text('seq',signed ? 'Journal entry '+r.seq : r.event);
  text('caseTitle',r.label); text('gate','Gate · '+r.gate+'   /   Contract · '+r.contract);
  compare(r);
  text('receiptLabel',signed?'WD05 · Signed receipt':'Input · No signed receipt');
  text('screenLabel',numericCase?'WD07 · Rule screen':'WD07 · Rule result');
  text('historical',r.historical); text('result',r.result);
  $('result').className='chip '+statusClass(r.result);
  text('meaning',numericCase ? 'This screen applies to the selected quantity. It does not change a historical handoff or authorise use.' : (meanings[r.result] || 'Review the recorded findings.'));
  text('receiptNote',!signed ? 'Standalone test · '+r.event : (mode!=='history' ? 'Original event '+r.event : (r.historical==='HELD' ? 'The recipient held this package.' : 'The recipient accepted this delivery for its stated use.')));
  numeric(r);
  $('actions').innerHTML = r.actions.length ? '<h3>Recorded actions</h3><ul>'+r.actions.map(a=>'<li>'+esc(a)+'</li>').join('')+'</ul>' : '';
  text('checkTitle','Rule checks · '+r.checks.length);
  $('expand').hidden = r.checks.length===0;
  const show = r.checks.some(c=>c.state!=='PASS');
  $('checks').innerHTML = r.checks.map((c,i) =>
    '<details class="rule"'+((show ? c.state!=='PASS' : i===0) ? ' open' : '')+'>'+
    '<summary>'+chip(c.state)+'<span class="mono">'+esc(c.id)+'</span><strong>'+esc(c.title)+'</strong></summary>'+
    '<div class="inside"><p>'+esc(c.reason)+'</p>'+diagnostics(c)+fields(c.observed)+
    (c.decisions.length ? '<div class="references">Decision points '+c.decisions.map(k=>'<code>'+esc(k)+'</code>').join('')+'</div>' : '')+
    '</div></details>').join('') || '<p class="note">No individual rule result was recorded for this case.</p>';
  expandLabel();
  $('trace').open=$('facts').open=false;
  const trace={'Source event':r.event,'Contract':r.contract};
  if(r.cepc) trace.CEPC=r.cepc;
  if(r.tcns?.length) trace.TCNs=r.tcns.join('\n');
  if(signed){
    trace['WD05 receipt']=r.receipt_sha256;
    trace['WD05 trust anchor']=data.anchor_sha256;
  }
  for(const [name,value] of [['WD07 policy',data.policy_sha256],['WD07 engine',data.engine_sha256],
      ['Selectors',data.selectors_sha256],['WD07 evidence',r.evidence_sha256]]) if(value) trace[name]=value;
  $('traceBody').innerHTML='<p class="note">Digests use SHA-256. The rule findings and quantitative assessments are derived records.</p>'+fields(trace);
  text('factBody',format(r.facts));
}
function clearFilters(){
  $('search').value=''; $('filter').value='';
}
function setHash(push){
  const h='#'+encodeURIComponent(current.id);
  if(location.hash!==h) history[push ? 'pushState' : 'replaceState'](null,'',h);
}
function select(r,reset=false,move=false,changeHash=true){
  if(!r) return;
  current=r; mode=modeFor(current);
  if(reset) clearFilters();
  if(changeHash) setHash(true);
  detail(); list();
  if(move){
    $('detail').focus({preventScroll:true});
    if(window.innerWidth<=805 || $('detail').getBoundingClientRect().top < 0) $('detail').scrollIntoView();
  }
}
function fromLink(){
  let id='';
  try { id=decodeURIComponent(location.hash.slice(1)); } catch {}
  select(byId.get(id) || first,true,false,false);
}
text('nh',data.records.length); text('ns',data.scenarios.length); text('ne',data.engineering.length);
for(const [id,rows] of Object.entries(sections)){
  $(id).disabled=!rows.length;
  $(id).onclick=()=>select(id==='history'?first:rows[0],true);
}
for(const id of ['events','focus']) $(id).onclick=e=>{
  const btn=e.target.closest('button[data-id]');
  if(btn) select(byId.get(btn.dataset.id),id==='focus',true);
};
$('search').oninput=()=>list(true);
$('filter').onchange=()=>list(true);
$('clear').onclick=()=>{clearFilters();list();$('search').focus();};
$('return').onclick=()=>{$('search').focus({preventScroll:true});$('events').parentElement.scrollIntoView();};
$('checks').addEventListener('toggle',expandLabel,true);
$('expand').onclick=()=>{
  const open=!!$('checks').querySelector('details:not([open])');
  for(const d of $('checks').querySelectorAll('details')) d.open=open;
  expandLabel();
};
window.addEventListener('hashchange',fromLink);
fromLink();
</script>
</body>
</html>
"""
