"""Build or verify the standalone reader for the synthetic 21-50 documentation replay."""
import argparse
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
CURRENT = HERE.parent / "x21/output/csdb/current"
PAGE = HERE / "documentation.html"


def build():
    raw = (HERE / "report.json").read_bytes()
    report = json.loads(raw)
    xml = {}
    seen = set()
    for event in report["events"]:
        plan, attempts = event["plan"], event["attempts"]
        key = plan["aircraft"], plan["event"]
        if key in seen or len(attempts) != 3 or attempts[0]["trial"] != "DRAFT" or attempts[2]["trial"] != "RECHECK":
            raise ValueError(f"Unexpected attempts for {key}")
        seen.add(key)
        for row in attempts:
            dm = row["projection"]
            name = dm["filename"]
            if (Path(name).name != name or key != (dm["msn"], row["gate"])
                    or len(row["checks"]) != 9 or dm["qa"] != "unverified"):
                raise ValueError(f"Inconsistent scope for {key}")
            data = (CURRENT / name).read_bytes()
            if row["trial"] == "FALSE_NHA":
                if key != ("004", "DELIVERY"):
                    raise ValueError("Unexpected counterexample")
                data = data.replace(b"to the cabin floor crossbeam.", b"to the next higher assembly (NHA).")
            pin = hashlib.sha256(data).hexdigest()
            screen, = (m for m in row["structural_matches"] if m["file"] == name)
            record, = (r for r in row["evidence"]["records"] if r["issue_key"] == name)
            if (pin != dm["sha256"] or pin != screen["sha256"] or pin != record["payload_sha256"]
                    or dm["sentence"].encode() not in data):
                raise ValueError(f"XML disagrees with projection, screen or manifest for {key}")
            xml[pin] = data.decode("utf-8")
    if len(xml) != 3 or seen != {(m, e) for m in ("003", "004") for e in ("FIRST_FLIGHT", "DELIVERY")}:
        raise ValueError("Expected 4 events, 12 attempts and 3 XML representations")
    payload = json.dumps(dict(events=report["events"], xml=xml, report=hashlib.sha256(raw).hexdigest()),
                         ensure_ascii=True, separators=(",", ":")).replace("<", "\\u003c")
    return TEMPLATE.replace("@DATA@", payload).encode("utf-8")


TEMPLATE = r'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<title>21-50 · Support documentation | S-ATLAS</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f0f4f6;color:#152e43;font:16px/1.45 system-ui,sans-serif}
header{background:#102e43;color:#fff;border-top:5px solid #45d6bd}main,header>div,footer{max-width:1130px;padding:20px clamp(14px,3vw,34px);margin:auto}
header>div{padding-block:26px}header p{color:#c7e4ea;margin:6px 0 0}h1{font-size:clamp(23px,3vw,32px);line-height:1.2;letter-spacing:-.03em;margin:8px 0}
h2{font-size:18px;margin:0 0 12px;line-height:1.3}p{margin:5px 0}small,.key,label{font-size:12px;font-weight:700;letter-spacing:.07em;text-transform:uppercase}
small{color:#8ce5d4}.key,label{color:#465f72}.panel,details.outer{background:white;border:1px solid #d5dfe6;border-radius:12px;padding:18px;min-width:0;overflow-wrap:anywhere}
main{display:grid;gap:14px}.filters,.pair,.facts{display:grid;gap:13px;grid-template-columns:1fr 1.4fr 2fr}.pair{grid-template-columns:repeat(2,minmax(0,1fr))}
.facts{grid-template-columns:repeat(4,minmax(0,1fr));margin:15px 0 0;padding-top:12px;border-top:1px solid #cfdce3}
dt{font-weight:600;font-size:13px;color:#465f72}dd{margin:2px 0 0;font-weight:600}
select{font:600 15px system-ui;color:#152e43;background:#f7fafb;border:1px solid #9cadb8;width:100%;margin-top:5px;padding:11px 6px;border-radius:6px}
:focus-visible{outline:3px solid #1880aa;outline-offset:3px}label,select,summary{cursor:pointer;min-width:0}
.outcome{display:flex;gap:14px;align-items:flex-start}.badge{display:inline-block;padding:4px 10px;border-radius:6px;background:#ffe7c2;color:#873606;font-size:13px;font-weight:800;letter-spacing:.04em}
.pass{color:#075746;background:#ccf2e7}#status{font-size:17px;padding:7px 12px}.outcome h2{margin-bottom:4px}
code,pre{font:13px/1.5 ui-monospace,Consolas,monospace}code{overflow-wrap:anywhere}pre{max-height:420px;white-space:pre-wrap;overflow:auto;background:#edf3f6;border-radius:6px;padding:12px;margin:10px 0;overflow-wrap:anywhere}
.sentence{font-size:17px;padding-left:13px;border-left:3px solid #098578;margin:12px 0}.mismatch{border-color:#d2760e}
.muted,footer{font-size:14px;color:#435e70}.rule{padding:10px 0;border-top:1px solid #d5dfe6}.rule:last-child{padding-bottom:0}
summary{font-weight:650}summary .badge{margin:0 8px}summary code{font-weight:700;color:#20597a}details p{margin-top:8px}
footer{padding-top:0;overflow-wrap:anywhere}footer code{font-size:12px}#filename{display:block;margin:10px 0}
@media(max-width:720px){.filters,.pair{grid-template-columns:minmax(0,1fr)}.facts{grid-template-columns:repeat(2,minmax(0,1fr))}.outcome{flex-wrap:wrap}.panel,details.outer{padding:14px}.filters{gap:9px}main{grid-template-columns:minmax(0,1fr)}}
</style></head>
<body><header><div><small>S-ATLAS &nbsp; / &nbsp; AMPEL360 &nbsp; / &nbsp; WD08</small>
<h1>21-50 · Cooling pack support</h1>
<p>Documentation before first flight and each delivery. Synthetic evidence only.</p></div></header>
<main>
<noscript>Enable JavaScript to inspect the embedded report.</noscript>
<section class="panel filters" aria-label="Choose a replay">
<label>Aircraft<select id="msn"><option value="003">003 · STD</option><option value="004" selected>004 · CUSTOM</option></select></label>
<label>Gate<select id="gate"><option>FIRST_FLIGHT</option><option selected>DELIVERY</option></select></label>
<label>Attempt<select id="trial"><option>1 · Stored draft</option><option selected>2 · Negative control</option><option>3 · Hypothetical recheck</option></select></label></section>
<section class="panel" aria-live="polite" aria-atomic="true">
<div class="outcome"><span class="badge" id="status"></span><div><h2 id="condition"></h2><p id="reason"></p><p id="basis" class="muted"></p></div></div>
<dl class="facts" id="facts"></dl></section>
<div class="pair">
<section class="panel"><h2>Engineering evidence</h2><div class="key">Next higher assembly (NHA)</div><p id="nha"></p>
<div class="key">First load receiver</div><p id="receiver"></p><p class="sentence" id="expected"></p></section>
<section class="panel"><h2>Data Module · Issue 6</h2><code id="filename"></code>
<p id="sentence" class="sentence"></p><p id="screen" class="muted"></p></section>
</div>
<details class="outer" id="xmlbox"><summary>Read the selected XML</summary>
<p id="xmlnote"></p><code id="pin"></code><pre id="xml" tabindex="0" aria-label="Data Module XML"></pre></details>
<section class="panel"><h2 id="rulesTitle"></h2><p class="muted">Expand a rule to inspect its observations, predicates and findings.</p><div id="rules"></div></section>
<details class="outer"><summary>Required issues and observed records</summary><pre id="evidence" tabindex="0"></pre></details>
</main><footer><p>Both stored Data Modules remain unverified. A simulated pass cannot release a publication, clear a flight or accept an aircraft. The two first-flight scenarios are alternatives.</p>
<p>Offline snapshot. Review results are read from the bundled replay. No live checks run here.</p><code id="report"></code></footer>
<script>
"use strict";
const data=@DATA@;
const $=id=>document.getElementById(id);
function tag(name,value,cls=""){const el=document.createElement(name);el.className=cls;el.textContent=value;return el}
const put=(id,t)=>{$(id).textContent=t};
const labels={
 DRAFT:["Stored draft","The required verification and use-specific dispositions are absent."],
 GROUND_TASK_MISSING:["Missing ground maintenance task","The first-flight package omits the required ground maintenance entry."],
 STALE_COMPARISON:["Stale comparison","The comparison from Configuration Zero identifies an earlier test configuration."],
 RECIPIENT_ACCESS_MISSING:["Recipient access missing","The recipient cannot retrieve the required support description."],
 FALSE_NHA:["Wrong load receiver","The altered text assigns the loads to the NHA. The structural record identifies the cabin floor crossbeam."],
 RECHECK:["Hypothetical recheck","The scoped study passes only with assumed verification, disposition and access evidence. Aircraft readiness remains unassessed."]
};
function render(){
 const event=data.events.find(x=>x.plan.aircraft===$("msn").value&&x.plan.event===$("gate").value);
 const plan=event.plan, row=event.attempts[$("trial").selectedIndex], dm=row.projection;
 const changed=row.trial==="FALSE_NHA";
 $("trial").options[1].textContent="2 · "+labels[event.attempts[1].trial][0];
 put("status",row.result);$("status").className="badge"+(row.result==="PASS"?" pass":"");
 put("condition",labels[row.trial][0]+" · "+(row.basis==="COUNTERFACTUAL"?"Counterfactual":"Draft screen"));
 put("reason",labels[row.trial][1]);
 put("basis",plan.event_id+" · "+plan.configuration+" · "+plan.recipient+" · Required status "+plan.required_status);
 $("facts").replaceChildren();
 for(const [k,v] of [["Bracket",dm.bracket],["Support",dm.support],["Cabin",dm.cabin],["Findings",row.findings.join(", ")||"None"]]){
  const cell=tag("div","");cell.append(tag("dt",k),tag("dd",v));$("facts").append(cell)
 }
 put("nha",dm.nha+" · "+dm.nha_id);put("receiver",dm.receiver+" · "+dm.receiver_id);
 put("expected",dm.expected_sentence);put("filename",dm.filename);put("sentence",dm.sentence);
 $("sentence").className="sentence"+(dm.wording_ok?"":" mismatch");
 const screen=row.structural_matches.find(s=>s.file===dm.filename);
 put("screen","XSD passed · "+screen.applied+" structural Default BREX checks passed · QA "+dm.qa+".");
 put("xmlnote",changed?"In-memory negative control. The original XML remains unchanged.":"Original unverified XML, including in the hypothetical recheck.");
 put("pin","SHA-256 · "+dm.sha256);put("xml",data.xml[dm.sha256]);$("xml").scrollTop=0;
 put("rulesTitle","L-BREX · "+row.checks.length+" rules · "+row.findings.length+" findings");
 $("rules").replaceChildren();
 for(const r of row.checks){
  const item=tag("details","","rule");item.open=r.state!=="PASS";
  const head=tag("summary","");head.append(tag("code",r.id),tag("span",r.state,"badge"+(r.state==="PASS"?" pass":"")),r.title);
  const values=tag("pre",JSON.stringify({observed:r.observed,predicates:r.predicates,failed:r.failed,missing:r.missing,invalid:r.invalid},null,2));values.tabIndex=0;
  item.append(head,tag("p",r.reason),tag("p",r.owner+" · "+r.decisions.join(", "),"muted"),values);
  $("rules").append(item)
 }
 put("evidence",JSON.stringify({plan,observations:row.evidence},null,2));$("evidence").scrollTop=0;
}
put("report","report.json · SHA-256 · "+data.report);
for(const id of ["msn","gate","trial"])$(id).addEventListener("change",render);
render();
</script></body></html>
'''


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--write", action="store_true", help="refresh the offline replay page")
    args = cli.parse_args()
    page = build()
    if args.write:
        PAGE.write_bytes(page)
    if PAGE.read_bytes() != page:
        raise SystemExit("Stored page differs from the offline replay.")
    print("Verified 4 events, 12 attempts, 3 XML representations and the exact offline page.")
