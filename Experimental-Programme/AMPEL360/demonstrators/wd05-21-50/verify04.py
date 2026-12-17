"""WD04 synthetic example. Python 3.9+, standard library only.
Run python verify04.py. Add --build to create a fresh register04.sqlite.
"""
import json, re, sqlite3, hashlib, sys, copy
from pathlib import Path
from collections import Counter

root = Path(__file__).resolve().parent
data = json.loads((root / "register04.json").read_text(encoding="utf-8-sig"))
NS = "AMPEL360"
context = NS+"-00-21-50-0100"
icc = set("FA TA DB BQ LU MB RB TB FT PB BH DA DD DC WT QC TC PA TL QE".split())
routes = {"CPT-REQ-01","REQ-ARC-01","ARC-DES-01","DES-ANA-01","DES-ANA-02",
          "ANA-VER-01","REQ-VER-01","VER-CMP-01","CMP-REL-01","REL-MFG-01",
          "MFG-PRD-01","MFG-FAL-01","PRD-FAL-01","FAL-PUB-01"}
pins = dict(zip("TB0001 FT0001 PB0001 BH0001 DB0001 MB0001".split(), "03 02 04 02 01 02".split()))
def need(cond, message):
    if not cond:
        raise ValueError(message)
def code(s):
    return re.fullmatch(r"[A-HJ-NP-Z0-9]+(?:-[A-HJ-NP-Z0-9]+)*", s or "")
def serial(p):
    return p["serial"]
def validate(d):
    units, assets, pairs, nums, packages = {}, {}, set(), {}, {}
    decisions = {}
    for a in d["assets"]:
        k=a["kamc"]
        need(code(k) and re.fullmatch("KAM-"+context+r"-[A-HJ-NP-Z]{2}[0-9]{4}", k), "KAMC syntax")
        need(k[-6:-4] == a["icc"] and a["icc"] in icc, "ICC")
        need(k[-4:]!="0000" and a["designation"]=="&"+k[-6:], "designation")
        need(k not in assets and a["id"] not in units, "duplicate asset")
        need(a["store"].startswith("SSOT / ") and a["owner"], "source authority")
        assets[k]=a
        units[a["id"]]=a
    need(len(assets)==35, "asset count")
    for p in sorted(d["packages"],key=serial):
        c=p["cepc"]
        pair=p["src"]+"-"+p["dst"]+"-"+p["use"]
        need(pair in routes and p["contract"]=="CTR-"+pair and p["contract_revision"]=="01", "route")
        need(code(c) and c==f"CEP-{context}-{pair}-{serial(p):06d}" and 0<serial(p)<10**6, "CEPC syntax")
        need(c not in packages and serial(p) not in [q["serial"] for q in packages.values()], "duplicate issue")
        need(p["store"]=="CLDB" and p["rows"],"deposit")
        packages[c]=p
        for r in p["rows"]:
            t,k=r["tcn"],r["kamc"]
            need(code(t) and re.fullmatch(r"TCN-AMPEL360-[0-9]{10}",t) and int(t[-10:])>0, "TCN syntax")
            need(t not in nums,"reused TCN")
            need((c,k) not in pairs, "duplicate pair")
            need(k in assets and r["rev"]==assets[k]["rev"], "revision")
            if p["corrects"] is not None:
                need(r["prior"] in nums and nums[r["prior"]]==(p["corrects"],k), "predecessor")
            else:
                need(r["prior"] is None, "unexpected predecessor")
            pairs.add((c,k))
            nums[t]=(serial(p),k)
        decision="MATCH"
        if pair=="DES-ANA-01":
            need({r["kamc"][-6:]:r["rev"] for r in p["rows"]}==pins,"six required bindings")
            scopes={r["kamc"][-6:]:r["note"] for r in p["rows"]}
            if scopes["PB0001"]!="CAB-ISO" or scopes["MB0001"]!="CAB-ISO":
                decision="HELD"
        if p["dst"]=="PUB":
            need(p["target"]=="CSDB / publication intake" and p["src"]=="FAL","CSDB boundary")
            need({r["kamc"][-6:] for r in p["rows"]}==set("WT0003 PB0002 QC0004 QE0002 BH0003 MB0001 BH0002".split()),"FAL evidence")
            need(any(r["kamc"].endswith("PB0002") and r["note"]=="MSN 004 / BRK-004 / CAB-ISO" for r in p["rows"]),"FAL occurrence")
        else:
            need(p["target"].startswith("SSOT / "),"receiving workspace")
        need(decision==p["status"],"intake mismatch")
        decisions[c]=decision
    need(len(packages)==15 and len(pairs)==len(nums)==67,"population")
    need({k for c,k in pairs}==set(assets),"unbound asset")
    events={}
    for e in d["events"]:
        need(e["event"] not in events and e["cepc"] in packages and decisions[e["cepc"]]==e["verdict"], "event")
        if e["prior"]:
            need(events.get(e["prior"])==e["cepc"],"retry changed package")
        events[e["event"]]=e["cepc"]
    need(len(events)==16 and Counter(events.values())==Counter(x["cepc"] for x in d["packages"]+[next(p for p in d["packages"] if p["serial"]==2)]),"retry")
    return decisions

def manifest(item):
    return json.dumps(item,sort_keys=True,ensure_ascii=False,separators=(",",":"))
def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

def build(d):
    db=sqlite3.connect(":memory:")
    db.executescript("""
    PRAGMA foreign_keys=ON;
    CREATE TABLE ssot_kam(kamc TEXT PRIMARY KEY, rev TEXT, icc TEXT, designation TEXT,
        title TEXT, stage TEXT, owner TEXT, repository TEXT, legacy TEXT, UNIQUE(kamc,rev));
    CREATE TABLE ssot_dispatch(cepc TEXT PRIMARY KEY, manifest TEXT, sha256 TEXT, target TEXT);
    CREATE TABLE ssot_tci(tcn TEXT PRIMARY KEY, cepc TEXT REFERENCES ssot_dispatch, kamc TEXT, rev TEXT,
        prior_tcn TEXT REFERENCES ssot_tci, selection TEXT, legacy TEXT, UNIQUE(cepc,kamc),
        FOREIGN KEY(kamc,rev) REFERENCES ssot_kam(kamc,rev));
    CREATE TABLE ssot_journal(event TEXT PRIMARY KEY, cepc TEXT REFERENCES ssot_dispatch, result TEXT, retry_of TEXT REFERENCES ssot_journal);
    CREATE TABLE cldb_cep(cepc TEXT PRIMARY KEY, snapshot TEXT, sha256 TEXT, intake TEXT);
    CREATE TABLE cldb_event(event TEXT PRIMARY KEY, cepc TEXT, result TEXT, retry_of TEXT);
    CREATE TABLE csdb_intake(cepc TEXT PRIMARY KEY REFERENCES ssot_dispatch, msn TEXT, status TEXT, publication_release INTEGER CHECK(publication_release=0));
    CREATE VIEW cldb_trace AS SELECT t.tcn,t.cepc,t.kamc,t.rev,k.icc,k.title,k.repository,t.prior_tcn,t.selection,c.intake
        FROM ssot_tci t JOIN ssot_kam k USING(kamc,rev) JOIN cldb_cep c USING(cepc);
    """)
    for a in d["assets"]:
        db.execute("INSERT INTO ssot_kam VALUES(?,?,?,?,?,?,?,?,?)",tuple(a[k] for k in ("kamc","rev","icc","designation","title","stage","owner","store","legacy")))
    for p in sorted(d["packages"],key=serial):
        c=p["cepc"]
        doc=manifest(p)
        db.execute("INSERT INTO ssot_dispatch VALUES(?,?,?,?)",(c,doc,digest(doc),p["target"]))
        for r in p["rows"]:
            db.execute("INSERT INTO ssot_tci VALUES(?,?,?,?,?,?,?)",(r["tcn"],c,r["kamc"],r["rev"],r["prior"],r["note"],r["legacy"]))
        if p["dst"]=="PUB":
            db.execute("INSERT INTO csdb_intake VALUES(?,?,?,0)",(c,"004","REVIEW ONLY"))
    for e in d["events"]:
        db.execute("INSERT INTO ssot_journal VALUES(?,?,?,?)",(e["event"],e["cepc"],e["verdict"],e["prior"]))
    def recover():
        db.execute("DELETE FROM cldb_event")
        db.execute("DELETE FROM cldb_cep")
        for c,doc,h in db.execute("SELECT cepc,manifest,sha256 FROM ssot_dispatch"):
            need(digest(doc)==h,"integrity")
            db.execute("INSERT INTO cldb_cep VALUES(?,?,?,?)",(c,doc,h,json.loads(doc)["status"]))
        db.execute("INSERT INTO cldb_event SELECT * FROM ssot_journal")
        return [db.execute("SELECT * FROM "+tbl+" ORDER BY 1").fetchall() for tbl in ("cldb_cep","cldb_event","cldb_trace")]
    snap=recover()
    need([len(x) for x in snap]==[15,16,67] and recover()==snap,"recovery")
    need(db.execute("SELECT prior_tcn,selection FROM cldb_trace WHERE tcn='TCN-AMPEL360-0000000009'").fetchone()==("TCN-AMPEL360-0000000003","CAB-ISO"),"change")
    need(db.execute("SELECT COUNT(*) FROM csdb_intake WHERE publication_release=0").fetchone()[0]==1,"editorial approval")
    need(db.execute("PRAGMA integrity_check").fetchone()[0]=="ok" and not db.execute("PRAGMA foreign_key_check").fetchall(),"SQL")
    db.commit()
    return db

def test_negatives():
    cases=[
        ("KAMC syntax",lambda x:x["assets"][0].update(kamc="KAM-INVALID")),
        ("ICC",lambda x:x["assets"][0].update(icc="ZZ")),
        ("source authority",lambda x:x["assets"][0].update(store="CLDB")),
        ("deposit",lambda x:x["packages"][0].update(store="CSDB")),
        ("route",lambda x:x["packages"][0].update(dst="FAL")),
        ("CEPC syntax",lambda x:x["packages"][0].update(cepc="CEP-X")),
        ("TCN syntax",lambda x:x["packages"][3]["rows"][0].update(tcn="")),
        ("reused TCN",lambda x:x["packages"][4]["rows"][0].update(tcn="TCN-AMPEL360-0000000001")),
        ("duplicate pair",lambda x:x["packages"][3]["rows"].append(dict(x["packages"][3]["rows"][0],tcn="TCN-AMPEL360-0000009999"))),
        ("revision",lambda x:x["packages"][3]["rows"][0].update(rev="99")),
        ("predecessor",lambda x:x["packages"][4]["rows"][2].update(prior="TCN-AMPEL360-0000000004")),
        ("six required bindings",lambda x:x["packages"][4]["rows"].pop()),
        ("intake mismatch",lambda x:x["packages"][4]["rows"][2].update(note="CAB-STD")),
        ("CSDB boundary",lambda x:x["packages"][-1].update(target="SSOT / PLM")),
        ("FAL occurrence",lambda x:x["packages"][-1]["rows"][1].update(note="MSN 005")),
        ("retry changed package",lambda x:x["events"][-1].update(prior="EVT-2150-004")),
    ]
    for expected, mutate in cases:
        trial=copy.deepcopy(data)
        mutate(trial)
        try:
            validate(trial)
        except ValueError as exc:
            need(str(exc)==expected,f"expected {expected}, saw {exc}")
        else:
            raise AssertionError(expected)
    print(f"{len(cases)} deliberate defects detected as expected")
if __name__=="__main__":
    print("Synthetic registration checks:",dict(Counter(validate(data).values())))
    test_negatives()
    db=build(data)
    print("Rebuilt CLDB. 15 snapshots, 16 events, 67 TCIs. One review-only CSDB intake.")
    if "--build" in sys.argv:
        out=root/"register04.sqlite"
        if out.exists():
            raise SystemExit("Existing SQLite file preserved. To rebuild use a fresh directory.")
        target=sqlite3.connect(out)
        db.backup(target)
        target.close()
    db.close()
