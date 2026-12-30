"""Read-only navigation projection for the X21 demonstrator (standard library)."""
import hashlib
import json
from pathlib import Path
from xml.etree import ElementTree as ET


def _dmc(code):
    a = code.attrib
    return "-".join(("DMC", a["modelIdentCode"], a["systemDiffCode"], a["systemCode"],
                     a["subSystemCode"] + a["subSubSystemCode"], a["assyCode"],
                     a["disassyCode"] + a["disassyCodeVariant"],
                     a["infoCode"] + a["infoCodeVariant"], a["itemLocationCode"]))


def _table(header, rows):
    def row(cells):
        return "| " + " | ".join(str(c).replace("|", "&#124;") for c in cells) + " |"
    return "\n".join([row(header), row(["---"] * len(header)), *map(row, rows)])


def build(root):
    base = Path(root) / "demonstrators/x21"
    nodes, edges = [], []
    ids, links = set(), set()

    def read(rel):
        return json.loads((base / rel).read_text(encoding="utf-8"))

    def check(rel, sha):
        data = (base / rel).read_bytes()
        if hashlib.sha256(data).hexdigest() != sha:
            raise ValueError(f"X21 SHA-256 mismatch for {rel}")
        return data

    def add(key, kind, title, summary, body, src, msns=(), sns="21-50", **extra):
        if key in ids:
            raise ValueError(f"Duplicate X21 ID {key}")
        ids.add(key)
        nodes.append(dict(id=key, type=kind, title=title, summary=summary, body=body,
                          source="demonstrators/x21/" + src, msns=list(msns), sns=sns, **extra))

    def edge(a, b, label):
        if (a, b, label) not in links:
            edges.append({"from": a, "to": b, "label": label})
            links.add((a, b, label))

    index_file = "output/csdb/index.json"
    idx = read(index_file)
    apps = idx["applicable_descriptive_dms"]
    products = {p["SerialNo"]: p for p in idx["series"]}
    active = {Path(f).stem.split("_")[0]: Path(f).stem
              for f in idx["issues"] if f.startswith("current/")}
    xml_files = {}
    applicable = {s: set() for s in products}
    for path, digest in sorted(idx["issues"].items()):
        state, name = path.split("/")
        key = Path(name).stem
        xml_files[key] = digest
        src = "output/csdb/" + path
        dm = ET.fromstring(check(src, digest))
        code = dm.find(".//dmIdent/dmCode")
        dmc = _dmc(code)
        work = dm.find(".//dmIdent/issueInfo")
        issue = work.get("issueNumber") + "-" + work.get("inWork")
        locale = dm.find(".//dmIdent/language")
        lang = locale.get("languageIsoCode").upper() + "-" + locale.get("countryIsoCode")
        if key != f"{dmc}_{issue}_{lang}":
            raise ValueError(f"XML identity mismatch for {key}")
        status = "Current" if state == "current" else "Historical"
        detail = dm.findtext(".//dmTitle/techName") + " · " + dm.findtext(".//dmTitle/infoName")
        scope = dm.findtext(".//dmStatus/applic/displayText/simplePara")
        body = [f"**{detail}**", f"Applicability stated in the DM — {scope}."]
        sns = "-".join(dmc.split("-")[3:5])
        msns = sorted(products)
        kind = code.get("infoCode")
        if kind == "00W":
            topic, sns = "ACT · Applicability attributes", "00-00"
            edge("S1000D", key, "defines the structure of")
            body.append(_table(["Identifier", "Name", "Description"],
                               [(a.get("id"), a.findtext("name"), a.findtext("descr"))
                                for a in dm.findall(".//productAttribute")]))
        elif kind == "00P":
            topic, sns = "PCT · Configurations by serial number", "00-00"
            rows = [{a.get("applicPropertyIdent"): a.get("applicPropertyValue")
                     for a in row.findall("assign")} for row in dm.findall(".//product")]
            msns = [r["SerialNo"] for r in rows]
            keys = ["SerialNo", "series", "mountCode", "cabinConfig"]
            body.append(_table(keys, [[r[k] for k in keys] for r in rows]))
            if state == "current":
                if set(msns) != set(products) or any(
                        r[k] != products[r["SerialNo"]][k] for r in rows for k in keys):
                    raise ValueError("The PCT and X21 index disagree")
                for serial in msns:
                    edge(key, "MSN-" + serial, "identifies")
        else:
            tests = dm.findall(".//dmStatus/applic/evaluate/assert")
            msns = [s for s, p in products.items() if all(
                p[t.get("applicPropertyIdent")] == t.get("applicPropertyValues") for t in tests)]
            if state == "current":
                for s in msns:
                    applicable[s].add(name)
            topic = {"21-50": "Cooling pack support", "21-20": "Air distribution",
                     "21-90": "Vibration transmission"}[sns]
            topic += " · " + (products[msns[0]]["series"] if tests else "Common")
            edge(key, "SNS-" + sns, "describes")
            for section in dm.findall("./content/description/levelledPara"):
                body.append("### " + section.findtext("title"))
                body.extend("".join(p.itertext()) for p in section.findall("para"))
        body += ["### XML identity", f"`{key}`", f"`demonstrators/x21/{src}`",
                 f"SHA-256 `{digest}`", f"External BREX `{idx['external_brex']}`."]
        if state == "history":
            edge(active[dmc], key, "supersedes")
            body.append("The current selection by serial number excludes this historical version.")
        for ref in dm.findall(".//dmRefIdent/dmCode"):
            target = _dmc(ref)
            if target != "DMC-" + idx["external_brex"]:
                edge(key, active[target], "refers to")
        edge("CSDB", key, "retains" if state == "history" else "manages")
        add(key, "dm", f"{topic} · {issue}", f"{status} · {lang} · Unverified draft.",
            "\n\n".join(body), src, msns, sns, dmc=dmc, issue=issue, lang=lang, state=state)

    for s, p in products.items():
        key = "MSN-" + s
        if len(apps[s]) != 3 or applicable[s] != set(apps[s]):
            raise ValueError(f"X21 applicability mismatch for {key}")
        summary = f"{p['series']} · {p['mountCode']} · {p['cabinConfig']}"
        body = [f"The simulated configuration uses bracket `{p['part_number']}` and support "
                f"`{p['mountCode']}` at interface `{p['cabinConfig']}`.",
                "### Three current descriptive DMs",
                _table(["SNS", "XML identifier"], [
                    ("-".join(name.split("-")[3:5]), f"`{Path(name).stem}`") for name in apps[s]])]
        add(key, "msn", f"MSN {s} · {p['series']}", summary, "\n\n".join(body), index_file, [s])
        for name in apps[s]:
            edge(key, Path(name).stem, "applies")

    srcs = {f.stem: read("sources/" + f.name) for f in sorted((base / "sources").glob("*.json"))}
    for name, record in srcs.items():
        src = "sources/" + name + ".json"
        key = record["id"]
        scope = record.get("scope")
        scope = scope if isinstance(scope, dict) else {}
        series = scope.get("series", record.get("series"))
        msns = record.get("msns", scope.get("msns", ()))
        if name == "comfort_requirement":
            title = "Floor vibration comfort requirement"
            hz = record["required_hz"]
            summary = f"Simulated limit of {record['limit_m_s2']:.3f} m/s² at {len(hz)} frequencies."
            body = (f"The model evaluates unweighted RMS acceleration at `{record['sensor']}` "
                    f"from {min(hz)} to {max(hz)} Hz under an RMS force of {record['force_rms_N']:g} N. "
                    f"It increases the amplitude by {record['amplitude_allowance_fraction']:.0%} "
                    "and rejects the proposal if the adjusted value exceeds the limit at any frequency.")
            edge("REPORT-X21", key, "examines")
        elif name == "baseline":
            title = "Initial cooling pack configuration"
            summary = "Both change requests use the same baseline."
            body = (f"Bracket `{record['predecessor']['bracket']}` and support `{record['predecessor']['support']}`. "
                    "The changes preserve the duct routing and outlet geometry.")
            edge(key, "SNS-21-20", "preserves")
        elif name == "dynamics":
            title = "Dynamic model with two degrees of freedom"
            summary = f"Pack mass {record['pack_mass_kg']:g} kg · Sensor {record['sensor']}."
            body = "The simulation combines support and floor parameters to calculate the steady-state response at each frequency."
            edge(key, "SNS-21-90", "models")
        elif name == "static":
            title = "Static check inherited from G1"
            summary = "Static screening precedes the dynamic comparison."
            body = _table(["Layout", "Bits", "Scenario", "Result"], [
                (i, a["assessment"]["bits"], a["assessment"]["scenario"], a["assessment"]["status"])
                for i, a in record["records"].items()])
            for i in record["records"]:
                edge(key, "LAYOUT-" + i, "assesses")
            edge("CLDB", key, "retains")
        elif name.startswith("stack_"):
            title = f"{key} · Bracket {record['layout_id']}"
            summary = f"Bracket mass {record['bracket_mass_g']:.3f} g · Support {record['support_id']}."
            body = _table(["Order", "Change", "From", "To"], [
                (m["order"], m["mod"], m["from_id"], m["to_id"]) for m in record["modifications"]])
            body += (f"\n\nSupport stiffness {record['support_k_N_m']:g} N/m. "
                     f"Damping {record['support_c_Ns_m']:g} N·s/m.")
            edge(key, "LAYOUT-" + str(record["layout_id"]), "incorporates")
            edge(key, record["support_id"], "includes")
            edge(key, record["baseline"], "changes")
        elif name.startswith("cabin_"):
            p = record["profile"]
            title = f"{series} · Interface {p['id']}"
            summary = f"{record['request']} · Select the lightest bracket among the feasible alternatives."
            body = (f"Floor modal mass {p['floor_modal_mass_kg']:g} kg. "
                    f"Stiffness {p['floor_k_N_m']:g} N/m. Damping {p['floor_c_Ns_m']:g} N·s/m.")
            edge(key, record["inherited_static"], "inherits")
        elif name.startswith("disposition_"):
            title = f"Configuration decision · {record['choice']}"
            summary = "The simulated authority authorises preparation of the draft only."
            body = f"Issuer `{record['issuer']}`. Purpose `{record['purpose']}`. Publication is disabled."
            edge(key, record["choice"], "selects")
            for alt in record["rejected"]:
                edge(key, alt, "rejects")
        elif name.startswith("catalog_"):
            title = f"Occurrence catalogue · {series}"
            summary = f"{len(record['nodes'])} items at station {scope['station']}."
            body = _table(["Item", "Occurrence", "Rev."],
                          [(n["id"], n["occurrence"], n["revision"]) for n in record["nodes"]])
            for n in record["nodes"]:
                add(n["id"], "evidence", f"{n['id']} · {series}", n["name"],
                    f"Occurrence `{n['occurrence']}`, revision `{n['revision']}`. "
                    f"Configuration `{scope['stack']}` at interface `{scope['cabin']}`.", src, msns)
                edge(key, n["id"], "identifies")
        elif name.startswith(("plm_", "stress_")):
            is_plm = record["relation"] == "PART_OF"
            title = ("Next higher assembly" if is_plm else "Load receiver") + f" · {series}"
            subject, target = record["subject"], record["targets"][0]
            summary = f"{subject['id']} → {target['id']} · {record['relation']}"
            body = (f"Source `{record['owner']}`, station `{scope['station']}`. "
                    f"Direct relationship between `{subject['occurrence']}` and `{target['occurrence']}`.")
            edge(subject["id"], target["id"], "is part of" if is_plm else "transfers loads to")
            edge(key, subject["id"], "concerns")
            edge(key, target["id"], "identifies")
        else:
            continue
        add(key, "evidence", title, summary, body, src, msns)

    trace_file = "output/load_path_trace.json"
    records = read(trace_file)["records"]
    verified = "checks/verification.json"
    false = read(verified)["readback"]["FALSE_NHA"]
    rule = records[0]["decision"]["rule"]
    add(rule, "evidence", "When the DM can name the NHA as the load receiver",
        "The next higher assembly and the load receiver must be the same occurrence in the applicable configuration.",
        "Compare the identifier, revision and occurrence of both targets. "
        "If the targets differ, the DM names the receiver documented in the load analysis.\n\n"
        "### CUSTOM negative control\n\n"
        f"**{false['semantic_verdict']}** · {false['received'][0]}\n\n"
        f"**Expected wording** · {false['expected'][0]}", verified)
    edge("X21", rule, "applies")
    for record in records:
        series, d = record["series"], record["decision"]
        key = "PATH-" + series
        dm_id = Path(record["current_dm"]["ref"]).stem
        same = d["nha"] == d["receiver"]
        if same != (d["mode"] == "NHA") or d["rule"] != rule:
            raise ValueError(f"NHA decision mismatch for {key}")
        for ref in record["bindings"]:
            check(ref["ref"], ref["sha256"])
            edge(key, srcs[Path(ref["ref"]).stem]["id"], "relies on")
        for field in ("current_dm", "prior_dm"):
            ref = record[field]
            if xml_files[Path(ref["ref"]).stem] != ref["sha256"]:
                raise ValueError(f"XML trace mismatch for {key}")
        actual = ET.parse(base / "output" / record["current_dm"]["ref"])
        if [p.text for p in actual.findall("./content/description/levelledPara[1]/para")[2:]] != d["sentences"]:
            raise ValueError(f"Load path wording mismatch for {key}")
        body = _table(["Role", "ID", "Rev.", "Occurrence"],
                      [(role, n["id"], n["revision"], n["occurrence"]) for role, n in (
                          ("Support", d["subject"]), ("NHA", d["nha"]), ("Load receiver", d["receiver"]))])
        body += "\n\n### Wording in the DM\n\n" + "\n\n".join(d["sentences"])
        body += f"\n\nXPath `{record['claim_xpath']}`"
        summary = ("The mounting frame is both the NHA and the load receiver." if same else
                   "The cabin floor crossbeam receives the loads. The cooling pack installation assembly is the NHA.")
        add(key, "evidence", f"Load path · {series}", summary, body, trace_file, record["msns"])
        edge(key, rule, "applies")
        edge(key, d["receiver"]["id"], "reaches")
        edge(key, record["assessment"], "references")
        edge(key, record["disposition"], "references")
        edge(record["draft_request"], key, "specifies")
        edge(dm_id, key, "documents")

    journal = "output/events.jsonl"
    past = {}
    for line in (base / journal).read_text(encoding="utf-8").splitlines():
        e = json.loads(line)
        key, kind, series, p = e["id"], e["kind"], e["series"], e["payload"]
        canonical = json.dumps({k: v for k, v in e.items() if k != "sha256"},
                               sort_keys=True, separators=(",", ":"), allow_nan=False)
        if hashlib.sha256(canonical.encode()).hexdigest() != e["sha256"]:
            raise ValueError(f"Event hash mismatch for {key}")
        for ref in e["sources"]:
            check(ref["ref"], ref["sha256"])
        for parent in e["parents"]:
            if past[parent["id"]] != parent["sha256"]:
                raise ValueError(f"Parent event mismatch for {key}")
            edge(key, parent["id"], "derives from")
        past[key] = e["sha256"]
        if kind == "CHANGE":
            title = f"Change request {p['request']}"
            summary = f"The study compares two alternatives for cabin interface {p['interface']}."
            edge("X21", key, "initiates")
            edge(key, p["baseline"], "changes")
            edge(key, srcs["cabin_" + series]["id"], "configures")
        elif kind == "ASSESSMENT":
            title = f"{p['stack']} · {p['verdict']}"
            summary = (f"Adjusted peak {p['peak_m_s2']:.6f} m/s² at {p['frequency_hz']} Hz. "
                       f"Margin {p['margin_m_s2']:+.6f} m/s².")
            src = "output/" + p["response"]["ref"]
            data = json.loads(check(src, p["response"]["sha256"]))
            if data["context_sha256"] != p["context_sha256"] or data["verdict"] != p["verdict"]:
                raise ValueError(f"Assessment mismatch for {key}")
            response = "VIB-" + series + "-" + p["stack"]
            body = (f"{p['failed']} exceedances across {len(data['points'])} frequencies at "
                    f"`{data['sensor']}`. Accelerations and margins are in m/s².\n\n")
            body += _table(["Hz", "RMS", "Adjusted", "Margin", "Result"], [
                (a["frequency_hz"], f"{a['accel_rms_m_s2']:.6f}", f"{a['upper_m_s2']:.6f}",
                 f"{a['margin_m_s2']:+.6f}", a["verdict"]) for a in data["points"]])
            add(response, "evidence", f"Frequency response · {series} · {p['stack']}",
                summary, body, src, e["msns"])
            edge(key, response, "records")
            edge(key, p["stack"], "assesses")
            edge(response, data["requirement_id"], "checks")
            edge(response, data["model_id"], "uses")
            edge(response, srcs["cabin_" + series]["id"], "simulates")
        elif kind == "REACTIVATION":
            title = f"Reactivation of {p['stack']}"
            summary = (f"Changing the interface from {p['old_interface']} to {p['new_interface']} triggers a new calculation. "
                       f"The original rejection {p['original']} remains valid in its original context.")
            edge("AGES", key, "reactivates")
            edge(key, p["blocker"], "reassesses")
            edge(key, p["stack"], "retrieves")
        elif kind == "REVIEW":
            title = "Comparison of alternatives"
            summary = (f"Among the feasible options ({', '.join(p['feasible'])}), "
                       f"{p['recommended']} has the lightest bracket.")
            edge(key, p["recommended"], "recommends")
        elif kind == "DISPOSITION":
            title = f"Decision on {p['choice']}"
            summary = f"{p['record']} authorises drafting only for {p['choice']}."
            edge(key, p["record"], "records")
        elif kind == "DRAFT_REQUEST":
            title = "Draft request to the CSDB"
            summary = f"Bracket {p['part_number']} and support {p['support']} for topics {', '.join(p['topics'])}."
            edge(key, p["record"], "implements")
        elif kind == "RECEIPT":
            title = "CSDB receipt"
            summary = (f"{len(p['created'])} drafts created, {len(p['retained'])} retained, "
                       f"{len(p['archived'])} archived. Status {p['status']}.")
            for field, label in (("created", "creates"), ("retained", "retains"), ("archived", "archives")):
                for ref in p[field]:
                    target = Path(ref["ref"]).stem
                    if xml_files[target] != ref["sha256"]:
                        raise ValueError(f"Receipt mismatch for {target}")
                    edge(key, target, label)
        else:
            raise ValueError(kind)
        body = f"**{kind}** · `{e['sender']}` → `{e['receiver']}` · MSN {', '.join(e['msns'])}."
        body += f"\n\nSimulated event. No release or update to source records.\n\nSHA-256 `{e['sha256']}`"
        add(key, "event", f"{series} · {title}", summary, body, journal, e["msns"])
        if e["receiver"] in ("CLDB", "CSDB"):
            edge(key, e["receiver"], "sends to")
        if e["sender"] in ("CLDB", "CSDB"):
            edge(e["sender"], key, "issues")
    return nodes, edges
