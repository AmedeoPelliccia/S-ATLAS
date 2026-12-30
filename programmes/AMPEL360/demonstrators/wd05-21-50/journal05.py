"""S-ATLAS WD05. Deterministic AMPEL360 replay profile, never a production issuer."""
import csv
import hashlib
import io
import json
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path

import merkle05 as merkle
import pki05 as pki
import verify04 as legacy

BASE = Path(__file__).resolve().parent
ZERO = "0" * 64
PROFILE = "S-ATLAS/WD05/21-50/1"
SOURCE = BASE / "register04.json"
START = datetime(2026, 12, 17, 12, tzinfo=timezone.utc)  # Simulated clock, never a TSA.
CONTEXT = "AMPEL360-00-21-50-0100"
CHANGE_SCOPE = CONTEXT + "/BH0002@01/CUSTOM/MSN004/BRK-004"
D, J = "ssot_dispatch", "ssot_journal"
LOGS = (D, J)
PREFIX = 5


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def _subset(value):
    if value is None or type(value) in (str, bool):
        return
    if type(value) is int and abs(value) <= 9007199254740991:
        return
    if type(value) is list:
        for item in value:
            _subset(item)
        return
    if type(value) is dict:
        for key, item in value.items():
            check(type(key) is str and key.isascii(), "non-ASCII object key")
            _subset(item)
        return
    raise ValueError("outside WD05 canonical JSON subset")


def canon(value):
    _subset(value)
    return json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False,
                      separators=(",", ":")).encode("utf-8")


def parse(raw):
    obj = json.loads(raw.decode("utf-8"))
    check(canon(obj) == raw, "non-canonical or duplicate-key JSON")
    return obj


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def stamp(seconds):
    return (START + timedelta(seconds=seconds)).strftime("%Y-%m-%dT%H:%M:%SZ")


def authority(package):
    return "R-" + package["dst"], ("receipt", CONTEXT + "/" + package["dst"] + "/" + package["target"])


def permissions(data):
    result = dict(authority(p) for p in data["packages"])
    result["AUTH-01"] = ("disposition", CHANGE_SCOPE)
    result["AUDIT-01"] = ("checkpoint", CONTEXT + "/both-journals")
    return result


def signed_bytes(body):
    return b"S-ATLAS/WD05/" + body["kind"].encode("ascii") + b"\0" + canon(body)


def identity(trust, signer):
    grant = trust["policy"]["assignments"][signer]
    return dict(signer=signer, name=grant["name"], fingerprint=grant["fingerprint"])


def header(trust, signer, purpose, scope, seconds):
    return dict(profile=PROFILE, kind=purpose, authority_scope=scope, timestamp=stamp(seconds),
                policy_sha256=sha(canon(trust["policy"])), **identity(trust, signer))


def seal(body, trust, keys):
    return dict(body=body, signature=pki.sign(keys, trust, body["signer"], signed_bytes(body)))


def authenticate(envelope, expected, trust, root_pin):
    check(set(envelope) == {"body", "signature"}, "signed envelope fields")
    body = envelope["body"]
    signed_time = datetime.strptime(expected["timestamp"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    who = pki.verify(trust, root_pin, expected["kind"], expected["authority_scope"],
                     signed_bytes(body), envelope["signature"], signed_time)
    check(who == expected["signer"] and canon(body) == canon(expected),
          "signed context, identity or decision mismatch")


def inventory(root, data):
    """Hash delivered bytes as opaque bytes, never by running an enclosed program."""
    top = root / "payloads"
    index, content = {}, {}
    for package in data["packages"]:
        for row in package["rows"]:
            tcn = row["tcn"]
            folder = top / tcn
            check(not folder.is_symlink() and folder.is_dir(), "missing binding " + tcn)
            entries = []
            for item in sorted(folder.iterdir(), key=lambda p: p.name):
                check(not item.is_symlink() and item.is_file() and
                      re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", item.name), "unsafe payload path")
                raw = item.read_bytes()
                check(len(raw) > 0, "empty payload")
                content[tcn, item.name] = raw
                entries.append(dict(tcn=tcn, kamc=row["kamc"], rev=row["rev"], selection=row["note"],
                                    path=item.relative_to(root).as_posix(), length=len(raw), sha256=sha(raw)))
            check(entries, "empty binding " + tcn)
            index[tcn] = entries
    check(not top.is_symlink() and {p.name for p in top.iterdir()} == set(index), "unexpected payload set")
    return index, content


def disposition(data, content, trust, compliance_hash):
    copies, evidence = [], {}
    for p in data["packages"]:
        for row in p["rows"]:
            tcn, code = row["tcn"], row["kamc"][-6:]
            if code == "BH0002":
                copies.append(content[tcn, "BH0002.json"])
            if code in ("QC0002", "BH0001", "MB0001") and p["serial"] in (2, 10):
                evidence[tcn] = sha(content[tcn, code + ".json"])
    check(len(copies) == 4 and len(set(copies)) == 1, "BH0002 copies disagree")
    claim = parse(copies[0])
    check(claim["kamc"] == "KAM-" + CONTEXT + "-BH0002" and claim["rev"] == "01"
          and claim["msn"] == "004" and claim["bracket_serial"] == "BRK-004"
          and claim["publication_release"] is False and claim["manufacturing_release"] is False,
          "BH0002 applicability or authority")
    return dict(**header(trust, "AUTH-01", "disposition", CHANGE_SCOPE, 630),
                record=claim, record_sha256=sha(copies[0]), evidence=evidence,
                compliance_entry=compliance_hash)


def dispatch(package, seq, previous, index, change):
    # A frozen dispatch never purports to know a future receipt.
    manifest = {k: v for k, v in package.items() if k != "status"}
    files = [desc for row in package["rows"] for desc in index[row["tcn"]]]
    files.sort(key=lambda f: (f["tcn"], f["path"]))
    manifest["files"] = files
    manifest["profile"] = PROFILE
    bind = any(r["kamc"].endswith("BH0002") for r in package["rows"])
    if bind:
        check(change is not None, "missing disposition")
        manifest["disposition_sha256"] = sha(canon(change))
    body = dict(profile=PROFILE, journal=D, seq=seq, prev_hash=previous, timestamp=stamp(seq*60),
                issuer=package["src"] + "/fixture-issuer", cepc=package["cepc"],
                manifest_sha256=sha(canon(manifest)),
                payload_root=merkle.root([canon(f) for f in files]), files=len(files))
    return manifest, body


def receipt(package, event, seq, previous, dispatch_body, trust, content):
    checks = ["binding revisions", "payload digests", "destination and scope"]
    reason = "Fixture intake checks passed for the declared purpose."
    verdict = "ACCEPTED"
    if package["contract"] == "CTR-DES-ANA-01":
        bom = next(r for r in package["rows"] if r["kamc"].endswith("PB0001"))
        rows = list(csv.DictReader(io.StringIO(content[bom["tcn"], "PB0001.csv"].decode("utf-8-sig"))))
        choices = {r["interface"] for r in rows if r["interface"] in {"CAB-STD", "CAB-ISO"}}
        check(choices == {bom["note"]}, "BOM selection mismatch")
        checks.append("CUSTOM support interface")
        if choices != {"CAB-ISO"}:
            verdict = "HELD"
            reason = "CAB-STD supplied for CUSTOM. Correct the parts selection to CAB-ISO in a new issue."
    if package["dst"] == "PUB":
        ids = {r["kamc"][-6:]: r["tcn"] for r in package["rows"]}
        install = parse(content[ids["WT0003"], "WT0003.json"])
        interface = parse(content[ids["MB0001"], "MB0001.json"])
        actual = list(csv.DictReader(io.StringIO(content[ids["PB0002"], "PB0002.csv"].decode("utf-8-sig"))))
        check(install["msn"] == "004" and install["bracket_serial"] == "BRK-004"
              and install["occurrence"] == interface["occurrence"]
              and interface["load_receiver"] == "XBM-5300-02"
              and interface["next_higher_assembly"] == "ASSY-2150-02"
              and any(r["serial"] == "BRK-004" for r in actual)
              and all(r["msn"] == install["msn"] and r["station"] == install["station"]
                      and r["interface"] == interface["interface"] for r in actual),
              "FAL occurrence or physical load path")
        checks.append("MSN 004, installed occurrence and evidence set")
        reason = "MSN 004 / BRK-004. Editorial intake only. No publication release."
    if event["prior"]:
        reason = "Identical CEP retried. Preserve the earlier effect only."
    check(verdict == {"HELD":"HELD", "MATCH":"ACCEPTED"}[event["verdict"]], "legacy verdict conflict")
    signer, (kind, scope) = authority(package)
    return dict(**header(trust, signer, kind, scope, seq*60+15), journal=J, seq=seq, prev_hash=previous,
                event=event["event"], receipt_id="RCPT-" + event["event"], retry_of=event["prior"],
                cepc=event["cepc"], dispatch_hash=sha(canon(dispatch_body)),
                manifest_sha256=dispatch_body["manifest_sha256"], payload_root=dispatch_body["payload_root"],
                contract=package["contract"], contract_revision=package["contract_revision"],
                tcns=[r["tcn"] for r in package["rows"]], checks=checks, reason=reason,
                target=package["target"], purpose=package["purpose"], applicability=package["scope"],
                verdict=verdict, permitted_use=package["purpose"] if verdict=="ACCEPTED" else "NONE",
                duplicate_effect=False, publication_release=False)


def checkpoint(leaves, trust, previous=None):
    heads = {name:dict(size=len(items), root=merkle.root(items), head=sha(items[-1]))
             for name, items in leaves.items()}
    when = PREFIX*60+30 if previous is None else 16*60+30
    return dict(**header(trust, "AUDIT-01", "checkpoint", CONTEXT+"/both-journals", when),
                logs=heads, previous_checkpoint=ZERO if previous is None else sha(canon(previous)))


def anchor(trust, current):
    return dict(profile=PROFILE, root_pin=pki.root_pin(trust), trust_sha256=sha(canon(trust)),
                reference_sha256=sha(SOURCE.read_bytes()), checkpoint_sha256=sha(canon(current)))

def replay(root, trust, signer):
    """Derive expected data. signer(path, expected) either issues OR verifies each envelope."""
    data = legacy.data
    legacy.validate(data)
    index, content = inventory(root, data)
    packages = {p["cepc"]: p for p in data["packages"]}
    check([e["cepc"] for e in data["events"][:15]] == list(packages), "fixture order")
    db = legacy.build(data)
    try:
        return _project(db, data, index, content, packages, trust, signer)
    except BaseException:
        db.close()
        raise


def _project(db, data, index, content, packages, trust, signer):
    db.executescript("""
        ALTER TABLE ssot_dispatch ADD COLUMN seq INTEGER;
        ALTER TABLE ssot_dispatch ADD COLUMN prev_hash TEXT;
        ALTER TABLE ssot_dispatch ADD COLUMN entry_hash TEXT;
        ALTER TABLE ssot_dispatch ADD COLUMN payload_root TEXT;
        ALTER TABLE ssot_dispatch ADD COLUMN record TEXT;
        ALTER TABLE ssot_journal ADD COLUMN seq INTEGER;
        ALTER TABLE ssot_journal ADD COLUMN prev_hash TEXT;
        ALTER TABLE ssot_journal ADD COLUMN entry_hash TEXT;
        ALTER TABLE ssot_journal ADD COLUMN payload_root TEXT;
        ALTER TABLE ssot_journal ADD COLUMN dispatch_hash TEXT;
        ALTER TABLE ssot_journal ADD COLUMN signed_receipt TEXT;
        CREATE UNIQUE INDEX dispatch_position ON ssot_dispatch(seq);
        CREATE UNIQUE INDEX journal_position ON ssot_journal(seq);
        CREATE TABLE ssot_disposition(kamc TEXT, rev TEXT, sha256 TEXT, envelope TEXT,
            PRIMARY KEY(kamc,rev), FOREIGN KEY(kamc,rev) REFERENCES ssot_kam(kamc,rev));
        CREATE TABLE ssot_payload(path TEXT PRIMARY KEY, tcn TEXT REFERENCES ssot_tci(tcn),
            length INTEGER, sha256 TEXT);
        CREATE TABLE ssot_checkpoint(size_id TEXT PRIMARY KEY, envelope TEXT);
        DELETE FROM cldb_cep;
        DELETE FROM cldb_event;
    """)
    for descriptors in index.values():
        for f in descriptors:
            db.execute("INSERT INTO ssot_payload VALUES(?,?,?,?)", (f["path"], f["tcn"], f["length"], f["sha256"]))
    leaves, sent, receipts = {D: [], J: []}, {}, []
    previous = {D: ZERO, J: ZERO}
    change = prefix = None
    for i, event in enumerate(data["events"], 1):
        cepc = event["cepc"]
        p = packages[cepc]
        if cepc not in sent:
            manifest, entry = dispatch(p, i, previous[D], index, change)
            sent[cepc] = entry
            leaves[D].append(canon(entry))
            previous[D] = sha(leaves[D][-1])
            db.execute("""UPDATE ssot_dispatch SET manifest=?,sha256=?,seq=?,prev_hash=?,
                entry_hash=?,payload_root=?,record=? WHERE cepc=?""",
                (canon(manifest).decode(), entry["manifest_sha256"], i, entry["prev_hash"],
                 previous[D], entry["payload_root"], canon(entry).decode(), cepc))
        else:
            check(event["prior"] is not None, "retry missing predecessor")
        body = receipt(p, event, i, previous[J], sent[cepc], trust, content)
        signed = signer("receipts/" + event["event"] + ".json", body)
        raw = canon(signed)
        leaves[J].append(raw)
        previous[J] = sha(raw)
        receipts.append(dict(**body, entry_hash=previous[J]))
        db.execute("""UPDATE ssot_journal SET result=?,seq=?,prev_hash=?,entry_hash=?,payload_root=?,
            dispatch_hash=?,signed_receipt=? WHERE event=?""",
            (body["verdict"], i, body["prev_hash"], previous[J], body["payload_root"],
             body["dispatch_hash"], raw.decode(), event["event"]))
        if i == PREFIX:
            prefix = signer("checkpoints/first.json", checkpoint(leaves, trust))
        if p["serial"] == 10:
            check(body["verdict"] == "ACCEPTED", "missing compliance intake")
            change = signer("disposition/BH0002.json", disposition(data, content, trust, previous[J]))
            rec = change["body"]
            db.execute("INSERT INTO ssot_disposition VALUES(?,?,?,?)",
                       (rec["record"]["kamc"], rec["record"]["rev"], rec["record_sha256"], canon(change).decode()))
    final = signer("checkpoints/latest.json", checkpoint(leaves, trust, prefix))
    db.executemany("INSERT INTO ssot_checkpoint VALUES(?,?)",
                   [("first", canon(prefix).decode()), ("latest", canon(final).decode())])
    db.executescript("""
        INSERT INTO cldb_event SELECT event,cepc,result,retry_of FROM ssot_journal;
        INSERT INTO cldb_cep SELECT d.cepc,d.manifest,d.sha256,j.result
            FROM ssot_dispatch d JOIN ssot_journal j USING(cepc) WHERE j.retry_of IS NULL;
    """)
    db.commit()
    check(not db.execute("PRAGMA foreign_key_check").fetchall(), "fixture references")
    report = dict(files=len(content), unique_files=len({sha(b) for b in content.values()}),
                  bytes=sum(map(len,content.values())), receipts=receipts,
                  checkpoints=final["body"]["logs"],
                  disposition=dict(signer=rec["signer"], name=rec["name"], fingerprint=rec["fingerprint"],
                                   scope=CHANGE_SCOPE, decision=rec["record"]["decision"], sha256=rec["record_sha256"]))
    return db, leaves, prefix, final, report


def proof_set(leaves):
    return {log:dict(inclusion=[merkle.inclusion(items,i) for i in range(len(items))],
                     consistency=merkle.consistency(items,PREFIX)) for log,items in leaves.items()}


def audit_proofs(leaves, prefix, final, proofs):
    check(set(proofs)==set(LOGS), "proof coverage")
    for name in LOGS:
        items = leaves[name]
        old, new = (v["body"]["logs"][name] for v in (prefix, final))
        block = proofs[name]
        check(set(block)=={"inclusion","consistency"} and len(block["inclusion"])==len(items), "proof count")
        for idx, raw in enumerate(items):
            check(merkle.verify_inclusion(raw, idx, new["size"], block["inclusion"][idx], new["root"]),
                  "inclusion proof " + name)
        check(merkle.verify_consistency(old["size"],new["size"],old["root"],new["root"],block["consistency"]),
              "consistency proof " + name)
