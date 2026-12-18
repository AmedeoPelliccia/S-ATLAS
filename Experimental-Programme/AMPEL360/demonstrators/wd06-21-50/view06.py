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
<title>AMPEL360² · Cooling pack bracket · L-BREX decision explorer · S-ATLAS WD06</title>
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
.bar{min-height:53px;padding:8px 0}
.brand{display:flex;align-items:center;gap:10px;font-size:15px;font-weight:700;letter-spacing:.065em}
.brand svg{width:26px;height:26px}
.brand small{font-weight:500;letter-spacing:.03em;font-size:13px;border-left:1px solid #80939f;padding-left:12px;color:#dcf4f5}
.bar .edition{font:13px var(--mono);color:#e0e8ed}
.intro{padding:24px 0 17px}
.kicker{font-size:11px;font-weight:700;letter-spacing:.115em;text-transform:uppercase;color:var(--ocean)}
h1{font-size:clamp(25px,3vw,34px);line-height:1.2;letter-spacing:-.03em;margin:4px 0 6px}
.intro p,.note,.muted{color:var(--muted)}
.intro p{font-size:14px}
.chip{display:inline-block;background:#e8eef2;color:#304c60;border-radius:4px;font:700 12px/1.4 var(--mono);letter-spacing:.02em;padding:3px 8px;white-space:nowrap}
.PASS{background:#d9f4e8;color:#006349}
.HOLD{background:#ffedc4;color:#804305}
.BLOCK{background:#ffe5e1;color:#992d26}
.jump{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;margin-bottom:19px}
.jump button{border:1px solid var(--line);border-radius:8px;background:white;padding:11px 15px;display:grid;grid-template-columns:1fr auto;align-items:center;gap:3px 7px}
.jump button:hover,.jump button[aria-current=true]{border-color:var(--ocean);background:var(--wash)}
.jump strong{font-size:15px;font-weight:650}
.jump .mono{font-size:12px;color:var(--muted)}
.jump .chip{grid-row:1/3;grid-column:2}
.workspace{display:grid;grid-template-columns:minmax(304px,27%) minmax(0,1fr);align-items:start;gap:18px}
.panel{background:white;border:1px solid var(--line);border-radius:10px}
aside{overflow:hidden;position:sticky;top:10px}
.modes{display:flex;padding:5px;background:#e5ecee;gap:4px}
.modes button{flex:1;padding:9px 3px;text-align:center;border-radius:6px;color:var(--muted);font-size:14px;font-weight:600}
.modes button[aria-pressed=true]{color:white;background:var(--navy)}
.modes span{font:12px var(--mono);margin-left:5px}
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
article{padding:clamp(16px,2.1vw,30px);scroll-margin-top:9px}
#selected{font-weight:bold;font-family:var(--mono)}
.route{display:flex;align-items:center;gap:8px;flex-wrap:wrap;color:var(--muted);font-size:13px}
.route span{border-left:1px solid #c9d6db;padding-left:8px}
h2{font-size:clamp(21px,2.4vw,27px);line-height:1.25;letter-spacing:-.025em;margin:8px 0}
h3{font-size:17px}
.comparison{display:grid;grid-template-columns:1fr 1.45fr;border:1px solid var(--line);border-radius:8px;overflow:hidden;margin:17px 0}
.comparison>div{padding:15px 16px}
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
@media(max-width:1020px){
  .jump button{padding:10px;display:flex;flex-direction:column;align-items:flex-start;gap:3px}
  .workspace{gap:12px}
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
   S-ATLAS <small>PLCS² &nbsp; WD06</small>
  </div>
  <span class="edition">AMPEL360² · 21-50</span>
 </div>
</header>
<main class="wrap">
 <section class="intro">
  <div class="kicker">Lifecycle business rules · Decision explorer</div>
  <h1>Cooling pack bracket</h1>
  <p>Compare the original WD05 receipts with a retrospective L-BREX check. All records are synthetic. No result grants release.</p>
 </section>
 <nav id="focus" class="jump" aria-label="Key handoffs"></nav>
 <div class="workspace">
  <aside class="panel" aria-label="Find a case">
   <div class="modes">
    <button id="history" aria-pressed="true">History<span id="nh"></span></button>
    <button id="scenarios" aria-pressed="false">What if<span id="ns"></span></button>
   </div>
   <div class="searchbox">
    <div class="searchline">
     <input id="search" type="search" placeholder="Find event, TCN or rule" aria-label="Search current list" autocomplete="off">
     <select id="filter" aria-label="Filter by WD06 result">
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
     <div class="kicker">WD05 · Signed receipt</div>
     <span id="historical" class="chip"></span>
     <p id="receiptNote"></p>
    </div>
    <div>
     <div class="kicker">WD06 · Rule result</div>
     <span id="result" class="chip"></span>
     <p id="meaning"></p>
    </div>
   </div>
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
 <footer>Offline snapshot · WD06 screening records are unsigned. Use the independent verifier and a separately retained WD05 anchor to check the original evidence. This page performs no cryptographic checks or live decisions.</footer>
</main>
<script id="snapshot" type="application/json">__REPORT__</script>
<script>
"use strict";
const $ = id => document.getElementById(id);
const data = JSON.parse($('snapshot').textContent);
const all = [...data.records, ...data.scenarios];
const byId = new Map(all.map(r => [r.id, r]));
const isWhatIf = r => data.scenarios.includes(r);
const shortlist = [['001','Held delivery'],['002','Correction'],['003','Late retry'],['016','Editorial intake']];
const first = byId.get('EVT-2150-001') || data.records[0];
const esc = v => String(v ?? '').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;').replaceAll("'","&#39;");
const statusClass = state => ['PASS','HOLD','BLOCK'].includes(state) ? state : '';
const chip = v => '<span class="chip '+statusClass(v)+'">'+esc(v)+'</span>';
const format = v => typeof v === 'string' ? v : JSON.stringify(v,null,2);
const text = (id,v) => { $(id).textContent = v; };
const meanings = {
  PASS:'The evaluated rules found no barrier for the stated use. A separate authority must decide any release.',
  HOLD:'Resolve the finding before using the input for this task. This finding does not establish a physical failure.',
  BLOCK:'The requested action is outside the permitted conditions. The original signed decision remains unchanged.'
};
let current = first, whatIf = false;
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
  const rows = whatIf ? data.scenarios : data.records;
  const q = $('search').value.trim().toLowerCase(), f = $('filter').value;
  return rows.filter(r => (!f || r.result === f) && (!q || searchIndex.get(r.id).includes(q)));
}
function list(autoselect=false){
  const rows = visibleRows();
  if(autoselect && rows.length && !rows.includes(current)){
    current=rows[0]; setHash(false); detail();
  }
  $('detail').hidden = !rows.length;
  $('history').setAttribute('aria-pressed',String(!whatIf));
  $('scenarios').setAttribute('aria-pressed',String(whatIf));
  text('count',rows.length+' of '+(whatIf ? data.scenarios.length+' tests' : data.records.length+' receipts · journal order'));
  $('events').innerHTML = rows.map(r =>
    '<button data-id="'+esc(r.id)+'" aria-current="'+(r===current)+'"><span class="row"><span class="mono">'+
    esc(r.id)+'</span>'+chip(r.result)+'</span><span class="name">'+esc(r.label)+'</span><small>'+
    esc(whatIf ? 'Based on '+r.event : 'Entry '+String(r.seq).padStart(2,'0'))+' · '+esc(r.route)+'</small></button>'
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
  $('counter').hidden=!whatIf;
  if(!whatIf) return;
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
function detail(){
  const r=current;
  text('selected',r.id); text('route',r.route); text('seq','Journal entry '+r.seq);
  text('caseTitle',r.label); text('gate','Gate · '+r.gate+'   /   Contract · '+r.contract);
  compare(r);
  text('historical',r.historical); text('result',r.result);
  $('result').className='chip '+statusClass(r.result);
  text('meaning',meanings[r.result] || 'Review the recorded findings.');
  text('receiptNote',whatIf ? 'Original event '+r.event : (r.historical==='HELD' ? 'The recipient held this package.' : 'The recipient accepted this delivery for its stated use.'));
  $('actions').innerHTML = r.actions.length ? '<h3>Recorded actions</h3><ul>'+r.actions.map(a=>'<li>'+esc(a)+'</li>').join('')+'</ul>' : '';
  text('checkTitle','Rule checks · '+r.checks.length);
  $('expand').hidden = r.checks.length===0;
  const show = r.checks.some(c=>c.state!=='PASS');
  $('checks').innerHTML = r.checks.map((c,i) =>
    '<details class="rule"'+((show ? c.state!=='PASS' : i===0) ? ' open' : '')+'>'+
    '<summary>'+chip(c.state)+'<span class="mono">'+esc(c.id)+'</span><strong>'+esc(c.title)+'</strong></summary>'+
    '<div class="inside"><p>'+esc(c.reason)+'</p>'+fields(c.observed)+
    (c.decisions.length ? '<div class="references">Decision points '+c.decisions.map(k=>'<code>'+esc(k)+'</code>').join('')+'</div>' : '')+
    '</div></details>').join('') || '<p class="note">No individual rule result was recorded for this case.</p>';
  expandLabel();
  $('trace').open=$('facts').open=false;
  $('traceBody').innerHTML='<p class="note">Digest values use SHA-256. The receipt belongs to the source event. The screening and its evidence are derived records.</p>'+fields({
    'Source event':r.event,'CEPC':r.cepc,'Contract':r.contract,'TCNs':r.tcns.join('\n'),
    'WD05 receipt':r.receipt_sha256,'WD05 trust anchor':data.anchor_sha256,
    'WD06 policy':data.policy_sha256,'WD06 engine':data.engine_sha256,'WD06 evidence':r.evidence_sha256
  });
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
  current=r; whatIf=isWhatIf(current);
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
text('nh',data.records.length); text('ns',data.scenarios.length);
$('scenarios').disabled=!data.scenarios.length;
$('history').onclick=()=>select(first,true);
$('scenarios').onclick=()=>select(data.scenarios[0],true);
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
