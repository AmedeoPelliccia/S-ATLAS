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
            raise ValueError(f"X21 SHA-256 incoerente per {rel}")
        return data

    def add(key, kind, title, summary, body, src, msns=(), sns="21-50", **extra):
        if key in ids:
            raise ValueError(f"X21 ID duplicato {key}")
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
            raise ValueError(f"Identità XML incoerente {key}")
        status = "Corrente" if state == "current" else "Storico"
        detail = dm.findtext(".//dmTitle/techName") + " · " + dm.findtext(".//dmTitle/infoName")
        scope = dm.findtext(".//dmStatus/applic/displayText/simplePara")
        body = [f"**{detail}**", f"Applicabilità dichiarata nel DM — {scope}."]
        sns = "-".join(dmc.split("-")[3:5])
        msns = sorted(products)
        kind = code.get("infoCode")
        if kind == "00W":
            topic, sns = "ACT · Attributi di applicabilità", "00-00"
            edge("S1000D", key, "struttura")
            body.append(_table(["Identificatore", "Nome", "Descrizione"],
                               [(a.get("id"), a.findtext("name"), a.findtext("descr"))
                                for a in dm.findall(".//productAttribute")]))
        elif kind == "00P":
            topic, sns = "PCT · Configurazioni di serie", "00-00"
            rows = [{a.get("applicPropertyIdent"): a.get("applicPropertyValue")
                     for a in row.findall("assign")} for row in dm.findall(".//product")]
            msns = [r["SerialNo"] for r in rows]
            keys = ["SerialNo", "series", "mountCode", "cabinConfig"]
            body.append(_table(keys, [[r[k] for k in keys] for r in rows]))
            if state == "current":
                if set(msns) != set(products) or any(
                        r[k] != products[r["SerialNo"]][k] for r in rows for k in keys):
                    raise ValueError("PCT e indice X21 divergenti")
                for serial in msns:
                    edge(key, "MSN-" + serial, "identifica")
        else:
            tests = dm.findall(".//dmStatus/applic/evaluate/assert")
            msns = [s for s, p in products.items() if all(
                p[t.get("applicPropertyIdent")] == t.get("applicPropertyValues") for t in tests)]
            if state == "current":
                for s in msns:
                    applicable[s].add(name)
            topic = {"21-50": "Supporto del pack", "21-20": "Distribuzione dell’aria",
                     "21-90": "Trasmissione delle vibrazioni"}[sns]
            topic += " · " + (products[msns[0]]["series"] if tests else "Comune")
            edge(key, "SNS-" + sns, "descrive")
            for section in dm.findall("./content/description/levelledPara"):
                body.append("### " + section.findtext("title"))
                body.extend("".join(p.itertext()) for p in section.findall("para"))
        body += ["### Identità XML", f"`{key}`", f"`demonstrators/x21/{src}`",
                 f"SHA-256 `{digest}`", f"BREX esterna `{idx['external_brex']}`."]
        if state == "history":
            edge(active[dmc], key, "sostituisce")
            body.append("Copia storica esclusa dalla selezione corrente per matricola.")
        for ref in dm.findall(".//dmRefIdent/dmCode"):
            target = _dmc(ref)
            if target != "DMC-" + idx["external_brex"]:
                edge(key, active[target], "rimanda a")
        edge("CSDB", key, "conserva" if state == "history" else "gestisce")
        add(key, "dm", f"{topic} · {issue}", f"{status} · {lang} · Bozza non verificata.",
            "\n\n".join(body), src, msns, sns, dmc=dmc, issue=issue, lang=lang, state=state)

    for s, p in products.items():
        key = "MSN-" + s
        if len(apps[s]) != 3 or applicable[s] != set(apps[s]):
            raise ValueError(f"Applicabilità X21 incoerente {key}")
        summary = f"{p['series']} · {p['mountCode']} · {p['cabinConfig']}"
        body = [f"La configurazione simulata usa la staffa `{p['part_number']}` e il supporto "
                f"`{p['mountCode']}` all’interfaccia `{p['cabinConfig']}`.",
                "### Tre DM descrittivi correnti",
                _table(["SNS", "Identificatore XML"], [
                    ("-".join(name.split("-")[3:5]), f"`{Path(name).stem}`") for name in apps[s]])]
        add(key, "msn", f"MSN {s} · {p['series']}", summary, "\n\n".join(body), index_file, [s])
        for name in apps[s]:
            edge(key, Path(name).stem, "applica")

    srcs = {f.stem: read("sources/" + f.name) for f in sorted((base / "sources").glob("*.json"))}
    for name, record in srcs.items():
        src = "sources/" + name + ".json"
        key = record["id"]
        scope = record.get("scope")
        scope = scope if isinstance(scope, dict) else {}
        series = scope.get("series", record.get("series"))
        msns = record.get("msns", scope.get("msns", ()))
        if name == "comfort_requirement":
            title = "Requisito di comfort al pavimento"
            hz = record["required_hz"]
            summary = f"Limite simulato {record['limit_m_s2']:.3f} m/s² su {len(hz)} frequenze."
            body = (f"Il modello valuta l’accelerazione RMS non ponderata in `{record['sensor']}` "
                    f"da {min(hz)} a {max(hz)} Hz con una forza di {record['force_rms_N']:g} N RMS. "
                    f"La maggiorazione del {record['amplitude_allowance_fraction']:.0%} si applica "
                    "all’ampiezza. Basta un superamento per respingere la proposta.")
            edge("REPORT-X21", key, "esamina")
        elif name == "baseline":
            title = "Configurazione iniziale del pack"
            summary = "Riferimento comune alle due richieste di modifica."
            body = (f"Staffa `{record['predecessor']['bracket']}` e supporto `{record['predecessor']['support']}`. "
                    "Le modifiche mantengono il percorso dei condotti e la geometria delle uscite.")
            edge(key, "SNS-21-20", "preserva")
        elif name == "dynamics":
            title = "Modello dinamico a due gradi di libertà"
            summary = f"Pack da {record['pack_mass_kg']:g} kg · Sensore {record['sensor']}."
            body = "La simulazione combina i parametri del supporto e quelli del pavimento. Le risposte sono calcolate a regime per singole frequenze."
            edge(key, "SNS-21-90", "modella")
        elif name == "static":
            title = "Verifica statica ereditata da G1"
            summary = "Il filtro statico precede il confronto dinamico."
            body = _table(["Layout", "Bit", "Scenario", "Esito"], [
                (i, a["assessment"]["bits"], a["assessment"]["scenario"], a["assessment"]["status"])
                for i, a in record["records"].items()])
            for i in record["records"]:
                edge(key, "LAYOUT-" + i, "valuta")
            edge("CLDB", key, "conserva")
        elif name.startswith("stack_"):
            title = f"{key} · Staffa {record['layout_id']}"
            summary = f"Massa della staffa {record['bracket_mass_g']:.3f} g · Supporto {record['support_id']}."
            body = _table(["Ordine", "Modifica", "Da", "A"], [
                (m["order"], m["mod"], m["from_id"], m["to_id"]) for m in record["modifications"]])
            body += (f"\n\nRigidezza del supporto {record['support_k_N_m']:g} N/m. "
                     f"Smorzamento {record['support_c_Ns_m']:g} N·s/m.")
            edge(key, "LAYOUT-" + str(record["layout_id"]), "integra")
            edge(key, record["support_id"], "include")
            edge(key, record["baseline"], "modifica")
        elif name.startswith("cabin_"):
            p = record["profile"]
            title = f"{series} · Interfaccia {p['id']}"
            summary = f"{record['request']} · Minima massa della staffa fra le alternative ammissibili."
            body = (f"Massa modale del pavimento {p['floor_modal_mass_kg']:g} kg. "
                    f"Rigidezza {p['floor_k_N_m']:g} N/m. Smorzamento {p['floor_c_Ns_m']:g} N·s/m.")
            edge(key, record["inherited_static"], "eredita")
        elif name.startswith("disposition_"):
            title = f"Decisione di configurazione · {record['choice']}"
            summary = "L’autorità simulata autorizza esclusivamente la preparazione della bozza."
            body = f"Emittente `{record['issuer']}`. Mandato `{record['purpose']}`. Pubblicazione disabilitata."
            edge(key, record["choice"], "seleziona")
            for alt in record["rejected"]:
                edge(key, alt, "respinge")
        elif name.startswith("catalog_"):
            title = f"Catalogo delle occorrenze · {series}"
            summary = f"{len(record['nodes'])} elementi alla stazione {scope['station']}."
            body = _table(["Elemento", "Occorrenza", "Rev."],
                          [(n["id"], n["occurrence"], n["revision"]) for n in record["nodes"]])
            for n in record["nodes"]:
                add(n["id"], "evidence", f"{n['id']} · {series}", n["name"],
                    f"Occorrenza `{n['occurrence']}`, revisione `{n['revision']}`. "
                    f"Configurazione `{scope['stack']}` all’interfaccia `{scope['cabin']}`.", src, msns)
                edge(key, n["id"], "identifica")
        elif name.startswith(("plm_", "stress_")):
            is_plm = record["relation"] == "PART_OF"
            title = ("Assieme superiore" if is_plm else "Destinatario dei carichi") + f" · {series}"
            subject, target = record["subject"], record["targets"][0]
            summary = f"{subject['id']} → {target['id']} · {record['relation']}"
            body = (f"Fonte `{record['owner']}`, stazione `{scope['station']}`. "
                    f"Relazione diretta tra `{subject['occurrence']}` e `{target['occurrence']}`.")
            edge(subject["id"], target["id"], "appartiene a" if is_plm else "trasferisce carichi a")
            edge(key, subject["id"], "riguarda")
            edge(key, target["id"], "individua")
        else:
            continue
        add(key, "evidence", title, summary, body, src, msns)

    trace_file = "output/load_path_trace.json"
    records = read(trace_file)["records"]
    verified = "checks/verification.json"
    false = read(verified)["readback"]["FALSE_NHA"]
    rule = records[0]["decision"]["rule"]
    add(rule, "evidence", "Quando il DM può indicare la NHA",
        "L’assieme superiore e il destinatario dei carichi devono coincidere nella stessa configurazione.",
        "Si confrontano identificatore, revisione e occorrenza delle due destinazioni. "
        "Se divergono, il DM nomina il destinatario documentato dall’analisi dei carichi.\n\n"
        "### Controllo negativo CUSTOM\n\n"
        f"**{false['semantic_verdict']}** · {false['received'][0]}\n\n"
        f"**Testo atteso** · {false['expected'][0]}", verified)
    edge("X21", rule, "applica")
    for record in records:
        series, d = record["series"], record["decision"]
        key = "PATH-" + series
        dm_id = Path(record["current_dm"]["ref"]).stem
        same = d["nha"] == d["receiver"]
        if same != (d["mode"] == "NHA") or d["rule"] != rule:
            raise ValueError(f"Decisione NHA incoerente {key}")
        for ref in record["bindings"]:
            check(ref["ref"], ref["sha256"])
            edge(key, srcs[Path(ref["ref"]).stem]["id"], "si basa su")
        for field in ("current_dm", "prior_dm"):
            ref = record[field]
            if xml_files[Path(ref["ref"]).stem] != ref["sha256"]:
                raise ValueError(f"Traccia XML incoerente {key}")
        actual = ET.parse(base / "output" / record["current_dm"]["ref"])
        if [p.text for p in actual.findall("./content/description/levelledPara[1]/para")[2:]] != d["sentences"]:
            raise ValueError(f"Testo dei carichi incoerente {key}")
        body = _table(["Ruolo", "ID", "Rev.", "Occorrenza"],
                      [(role, n["id"], n["revision"], n["occurrence"]) for role, n in (
                          ("Supporto", d["subject"]), ("NHA", d["nha"]), ("Destinatario", d["receiver"]))])
        body += "\n\n### Testo nel DM\n\n" + "\n\n".join(d["sentences"])
        body += f"\n\nXPath `{record['claim_xpath']}`"
        summary = ("Il telaio è sia NHA sia destinatario dei carichi." if same else
                   "I carichi passano alla traversa del pavimento. La NHA è l’assieme di installazione.")
        add(key, "evidence", f"Percorso dei carichi · {series}", summary, body, trace_file, record["msns"])
        edge(key, rule, "applica")
        edge(key, d["receiver"]["id"], "raggiunge")
        edge(key, record["assessment"], "richiama")
        edge(key, record["disposition"], "richiama")
        edge(record["draft_request"], key, "specifica")
        edge(dm_id, key, "documenta")

    journal = "output/events.jsonl"
    past = {}
    for line in (base / journal).read_text(encoding="utf-8").splitlines():
        e = json.loads(line)
        key, kind, series, p = e["id"], e["kind"], e["series"], e["payload"]
        canonical = json.dumps({k: v for k, v in e.items() if k != "sha256"},
                               sort_keys=True, separators=(",", ":"), allow_nan=False)
        if hashlib.sha256(canonical.encode()).hexdigest() != e["sha256"]:
            raise ValueError(f"Hash evento incoerente {key}")
        for ref in e["sources"]:
            check(ref["ref"], ref["sha256"])
        for parent in e["parents"]:
            if past[parent["id"]] != parent["sha256"]:
                raise ValueError(f"Evento padre incoerente {key}")
            edge(key, parent["id"], "deriva da")
        past[key] = e["sha256"]
        if kind == "CHANGE":
            title = f"Richiesta di modifica {p['request']}"
            summary = f"Si confrontano due alternative sulla cabina {p['interface']}."
            edge("X21", key, "avvia")
            edge(key, p["baseline"], "modifica")
            edge(key, srcs["cabin_" + series]["id"], "configura")
        elif kind == "ASSESSMENT":
            title = f"{p['stack']} · {p['verdict']}"
            summary = (f"Picco maggiorato {p['peak_m_s2']:.6f} m/s² a {p['frequency_hz']} Hz. "
                       f"Margine {p['margin_m_s2']:+.6f} m/s².")
            src = "output/" + p["response"]["ref"]
            data = json.loads(check(src, p["response"]["sha256"]))
            if data["context_sha256"] != p["context_sha256"] or data["verdict"] != p["verdict"]:
                raise ValueError(f"Valutazione incoerente {key}")
            response = "VIB-" + series + "-" + p["stack"]
            body = (f"{p['failed']} superamenti su {len(data['points'])} frequenze al punto "
                    f"`{data['sensor']}`. Accelerazioni e margini in m/s².\n\n")
            body += _table(["Hz", "RMS", "Maggiorata", "Margine", "Esito"], [
                (a["frequency_hz"], f"{a['accel_rms_m_s2']:.6f}", f"{a['upper_m_s2']:.6f}",
                 f"{a['margin_m_s2']:+.6f}", a["verdict"]) for a in data["points"]])
            add(response, "evidence", f"Risposta in frequenza · {series} · {p['stack']}",
                summary, body, src, e["msns"])
            edge(key, response, "registra")
            edge(key, p["stack"], "valuta")
            edge(response, data["requirement_id"], "verifica")
            edge(response, data["model_id"], "usa")
            edge(response, srcs["cabin_" + series]["id"], "simula")
        elif kind == "REACTIVATION":
            title = f"Riattivazione di {p['stack']}"
            summary = (f"Il passaggio da {p['old_interface']} a {p['new_interface']} avvia un nuovo calcolo. "
                       f"Resta valido lo scarto originale {p['original']} nel contesto iniziale.")
            edge("AGES", key, "riattiva")
            edge(key, p["blocker"], "riesamina")
            edge(key, p["stack"], "recupera")
        elif kind == "REVIEW":
            title = "Confronto delle alternative"
            summary = (f"Fra le soluzioni ammissibili ({', '.join(p['feasible'])}) la massa minima "
                       f"della staffa corrisponde a {p['recommended']}.")
            edge(key, p["recommended"], "raccomanda")
        elif kind == "DISPOSITION":
            title = f"Decisione su {p['choice']}"
            summary = f"{p['record']} autorizza la sola bozza per {p['choice']}."
            edge(key, p["record"], "registra")
        elif kind == "DRAFT_REQUEST":
            title = "Richiesta di bozza alla CSDB"
            summary = f"Staffa {p['part_number']} e supporto {p['support']} per i temi {', '.join(p['topics'])}."
            edge(key, p["record"], "attua")
        elif kind == "RECEIPT":
            title = "Ricevuta CSDB"
            summary = (f"{len(p['created'])} bozze create, {len(p['retained'])} mantenute, "
                       f"{len(p['archived'])} archiviate. Stato {p['status']}.")
            for field, label in (("created", "crea"), ("retained", "mantiene"), ("archived", "archivia")):
                for ref in p[field]:
                    target = Path(ref["ref"]).stem
                    if xml_files[target] != ref["sha256"]:
                        raise ValueError(f"Ricevuta incoerente {target}")
                    edge(key, target, label)
        else:
            raise ValueError(kind)
        body = f"**{kind}** · `{e['sender']}` → `{e['receiver']}` · MSN {', '.join(e['msns'])}."
        body += f"\n\nEvento simulato. Nessun rilascio o aggiornamento delle fonti.\n\nSHA-256 `{e['sha256']}`"
        add(key, "event", f"{series} · {title}", summary, body, journal, e["msns"])
        if e["receiver"] in ("CLDB", "CSDB"):
            edge(key, e["receiver"], "invia a")
        if e["sender"] in ("CLDB", "CSDB"):
            edge(e["sender"], key, "emette")
    return nodes, edges
