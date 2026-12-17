"""Read-only projection of the G1 CLDB and conditional Pareto studies."""
import csv
import hashlib
import json
from pathlib import Path


CLDB = "demonstrators/cldb"
REPORTS = f"{CLDB}/reports"
ASSESSMENTS = f"{REPORTS}/assessments.csv"
WINDOWS = "experiments/21-50-windows/derived"
STATUS = {"pareto": "Sul fronte", "dominated": "Dominata", "reject": "Esclusa"}
REASON = {"displacement": "freccia", "nominal_stress": "tensione", "access": "accesso"}


def _num(value, places=3):
    return f"{float(value):.{places}f}".replace(".", ",")


def _table(headers, rows):
    def line(cells):
        return "| " + " | ".join(map(str, cells)) + " |"

    return "\n".join([line(headers), line(["---"] * len(headers)), *map(line, rows)])


def _interval(window):
    if window["pareto_somewhere"] == "0":
        return "Nessun intervallo"
    start = "[" if window["lower_closed"] == "1" else "("
    end = "]" if window["upper_closed"] == "1" else ")"
    lo = window["lower_bound"].replace(".", ",")
    hi = window["upper_bound"].replace(".", ",")
    return f"`{start}{lo} ; {hi}{end}`"


def _window_text(w):
    if not w:
        return ("Esclusa già in A. A vincoli invariati, aumentare i carichi proporzionalmente "
                "non può renderla ammissibile. La soglia diversa di B richiede un confronto separato.")
    text = [f"**Fronte di Pareto** · {_interval(w)}. Dominatori in A: {w['dominators_A']}."]
    if w["last_blockers"]:
        blockers = ", ".join(w["last_blockers"].split())
        if w["pareto_somewhere"] == "1":
            text.append(f"L’ultima geometria dominante è la {blockers}. Al limite inferiore è ancora "
                        "ammissibile. La candidata entra nel fronte solo oltre quel valore.")
        else:
            text.append(f"La {blockers} resta dominante finché la candidata è ammissibile nel dominio.")
    text.append("L’intervallo vale per λ da 1 a 1,15, con i vincoli di A. "
                "Gli estremi tra parentesi quadre sono inclusi.")
    return " ".join(text)


def _layout_body(rows, window, plan):
    a = rows["A"]
    bits = json.loads(a["definition"])["ribs_R01_first"]
    ribs = ", ".join(f"R{i:02}" for i, bit in enumerate(bits, 1) if bit == "1")
    outcomes = []
    for case, r in rows.items():
        limit = plan[case]["tip_mm"]
        reasons = ", ".join(REASON[k] for k in json.loads(r["reasons"])) or "—"
        outcomes.append([case, STATUS[r["verdict"]], _num(r["tip_mm"], 8),
                         _num(limit - float(r["tip_mm"]), 8), _num(r["stress_mpa"], 5),
                         r["obstructed"], reasons])
    table = _table(["Caso", "Esito", "Freccia (mm)", "Margine (mm)", "Tensione (MPa)",
                    "Varchi ostruiti", "Vincoli violati"], outcomes)
    return (f"### Geometria G1\n\n`{bits}` da R01 a R10. Nervature presenti: {ribs or 'nessuna'}. "
            f"Massa **{_num(a['mass_g'])} g**. Indice di costo **{_num(a['cost_index'])}**.\n\n"
            f"### Risposte e giudizi\n\n{table}\n\n"
            "Il margine è il limite di freccia meno la risposta. B cambia la soglia di A. "
            "C aumenta i carichi di A del 15%. Studio statico sintetico, senza approvazione di prodotto.\n\n"
            f"### Carichi proporzionali\n\n{_window_text(window)}\n\n"
            "### Impronte SHA-256 delle risposte\n\n"
            f"- A e B · `{a['digest']}`\n- C · `{rows['C']['digest']}`")


def build(root):
    """Return navigation nodes and directed edges without changing the source files."""
    root = Path(root)
    nodes, edges = [], []

    def data(source):
        return json.loads((root / source).read_text(encoding="utf-8-sig"))

    def records(source):
        with (root / source).open(encoding="utf-8-sig", newline="") as stream:
            return list(csv.DictReader(stream))

    def add(key, kind, title, summary, body, source):
        nodes.append(dict(id=key, type=kind, title=title, summary=summary, body=body,
                          source=source, sns="21-50", msns=[]))

    def connect(start, end, label):
        edges.append({"from": start, "to": end, "label": label})

    # Do not silently mix an updated assessment export with the older interval study.
    study = data(f"{WINDOWS}/summary.json")
    if hashlib.sha256((root / ASSESSMENTS).read_bytes()).hexdigest() != study["inputs"]["assessments.csv"]:
        raise ValueError("G1: assessments.csv differs from the interval study input")
    cases = "ABC"
    plan = data(f"{CLDB}/evidence/plan.json")["scenarios"]
    stats = {r["scenario"]: r for r in data(f"{REPORTS}/summary.json")["scenarios"]}
    rows = {i: {} for i in range(1024)}
    for r in records(ASSESSMENTS):
        group = rows[int(r["candidate_id"])]
        if r["scenario"] in group:
            raise ValueError("G1: duplicate assessment")
        group[r["scenario"]] = r
    if any(set(group) != set(cases) for group in rows.values()):
        raise ValueError("G1: incomplete scenario coverage")
    windows = {int(w["id"]): w for w in records(f"{WINDOWS}/windows.csv")}
    if set(windows) != {i for i, group in rows.items() if group["A"]["verdict"] != "reject"}:
        raise ValueError("G1: windows must cover exactly the feasible designs in A")
    fronts = {case: sorted((i for i in rows if rows[i][case]["verdict"] == "pareto"),
                           key=lambda i: float(rows[i][case]["mass_g"])) for case in cases}

    counts = study["counts"]
    family_table = _table(
        ["Caso", "Fattore λ", "Freccia limite (mm)", "Ammesse", "Sul fronte", "Massa minima (g)"],
        [[s, _num(plan[s]["load_factor"]), _num(plan[s]["tip_mm"]), stats[s]["feasible"],
          len(fronts[s]), _num(rows[fronts[s][0]][s]["mass_g"])] for s in cases])
    add("FAMILY-G1", "family", "G1 · Staffa del pack di raffreddamento",
        "Dieci nervature opzionali, 1.024 geometrie e 3.072 valutazioni statiche.",
        "### Come leggere una geometria\n\n"
        "Il primo bit a sinistra codifica R01 e vale 1. L’ultimo codifica R10 e vale 512. "
        "Il numero della geometria somma i valori delle nervature presenti.\n\n"
        f"### Scenari indipendenti a partire da A\n\n{family_table}\n\n"
        "Si minimizzano massa e indice di costo tra le geometrie che rispettano i vincoli. "
        "Una geometria ne domina un’altra se non peggiora alcun obiettivo e ne migliora almeno uno.\n\n"
        "### Che cosa si perde osservando solo gli estremi\n\n"
        f"Fra A e C, {counts['union']} geometrie raggiungono il fronte. "
        f"Di queste, {counts['interior_only']} compaiono solo a carichi intermedi. "
        f"Tra le ammissibili in A, {counts['no_window_feasible_A']} restano fuori dal fronte per tutto lo studio. "
        "Gli intervalli derivano dal modello lineare con popolazione, obiettivi e vincoli di A invariati. "
        "B modifica un vincolo e richiede una valutazione separata. "
        "I risultati riguardano il modello sintetico G1 e non qualificano una staffa per il volo.",
        f"{CLDB}/README.md")
    for start, end, verb in [
        ("CLDB", "FAMILY-G1", "conserva"), ("AGES", "FAMILY-G1", "riesamina"),
        ("SNS-21-50", "FAMILY-G1", "include"), ("FAMILY-G1", "REPORT-CLDB", "rimanda a"),
        ("FAMILY-G1", "REPORT-AGES", "rimanda a"), ("FAMILY-G1", "REPORT-WINDOWS", "rimanda a"),
        ("QAOA", "FAMILY-G1", "esplora"), ("X21", "LAYOUT-597", "confronta"),
        ("X21", "LAYOUT-682", "confronta")]:
        connect(start, end, verb)

    titles = {"A": "Riferimento", "B": "Soglia di freccia più alta", "C": "Carichi maggiorati del 15%"}
    explanations = {
        "A": "Il primo calcolo stabilisce il riferimento per due variazioni indipendenti.",
        "B": "Si riusano le risposte fisiche di A. La 341 rientra grazie alla nuova soglia.",
        "C": "Si ricalcolano tutte le risposte. Le 19 geometrie del fronte di A sono ora escluse. "
             "Cinque alternative prima dominate entrano nel fronte."}
    for s in cases:
        key, p, stat = f"SCENARIO-{s}", plan[s], stats[s]
        front = fronts[s]
        if len(front) != stat["front"]:
            raise ValueError(f"G1: inconsistent front count for {s}")
        table = _table(["Geometria", "Massa (g)", "Costo (indice)", "Freccia (mm)", "Tensione (MPa)"],
                       [[i, _num(r["mass_g"]), _num(r["cost_index"]), _num(r["tip_mm"], 8),
                         _num(r["stress_mpa"], 5)] for i in front for r in [rows[i][s]]])
        add(key, "scenario", f"Scenario {s} · {titles[s]}",
            f"{stat['feasible']} ammesse, {len(front)} sul fronte. La più leggera è la {front[0]}.",
            f"### Condizioni\n\n{explanations[s]}\n\n"
            f"Fattore λ **{_num(p['load_factor'])}**, freccia ≤ **{_num(p['tip_mm'])} mm**, "
            f"tensione ≤ **{p['stress_MPa']} MPa**, nessun varco ostruito. "
            f"Su {stat['assessed']} geometrie, {stat['rejected']} sono escluse e {stat['dominated']} sono dominate.\n\n"
            f"### Fronte in ordine di massa crescente\n\n{table}\n\n"
            f"Operazione `{stat['execution']}` · Esito `{stat['outcome']}`. "
            "La valutazione non ratifica una configurazione.",
            f"{CLDB}/events/{s}.json")
        connect("FAMILY-G1", key, "valuta")
        if s != "A":
            connect(key, "SCENARIO-A", "varia")
        for i in front:
            connect(key, f"LAYOUT-{i}", "include nel fronte")

    for i, group in rows.items():
        key = f"LAYOUT-{i}"
        w = windows.get(i)
        if group["A"]["digest"] != group["B"]["digest"] or (w and w["parent_digest"] != group["A"]["digest"]):
            raise ValueError(f"G1: inconsistent physical response for {i}")
        summary = " · ".join(f"{s} {STATUS[group[s]['verdict']].lower()}" for s in cases)
        add(key, "layout", f"Staffa {i} · G1", summary, _layout_body(group, w, plan), ASSESSMENTS)
        connect(key, "FAMILY-G1", "appartiene a")
        if w:
            for blocker in w["last_blockers"].split():
                connect(key, f"LAYOUT-{blocker}", "ha come ultimo dominatore")

    add("REVIEW-341", "review", "341 · Riaprire una scelta quando cambia la soglia",
        "La stessa risposta fisica produce due giudizi diversi.",
        "### Da A a B\n\n"
        f"La freccia della 341 è **{_num(rows[341]['A']['tip_mm'], 8)} mm**. "
        "Supera il limite di A, 0,550 mm. Con il limite di B, 0,650 mm, "
        "la 341 diventa la geometria ammissibile più leggera. "
        "Se si conservassero solo le ammissibili di A, il riesame la perderebbe.\n\n"
        "La proposta B è in attesa di revisione. La variazione di soglia è un’ipotesi sperimentale.",
        f"{REPORTS}/proposal_B.json")
    connect("REVIEW-341", "LAYOUT-341", "riesamina")
    connect("REVIEW-341", "SCENARIO-B", "ricostruisce")
    sweep = {r["factor"]: r for r in records(f"{WINDOWS}/sweep.csv")}
    for entering, leaving, before, after, note in [
        (405, 597, "1.002", "1.003",
         "La 597 supera il limite di freccia. Nel test separato D la stessa sostituzione avviene "
         "escludendo la 597 dalla popolazione, senza modificare i carichi."),
        (921, 933, "1.146", "1.147",
         "La 921 sfugge a una ricerca limitata alla distanza di Hamming 2 dal fronte di A. "
         "Il confronto completo la recupera quando esce la 933.")]:
        key = f"REVIEW-{entering}"
        w = windows[entering]
        table = _table(["λ", "Ammesse", "Sul fronte", f"Staffa {leaving}", f"Staffa {entering}"],
                       [[f.replace(".", ","), sweep[f]["feasible"], sweep[f]["pareto"],
                         *["Sul fronte" if str(i) in sweep[f]["ids"].split() else "Fuori dal fronte"
                           for i in (leaving, entering)]] for f in (before, after)])
        add(key, "review", f"{leaving} → {entering} · Cambia la composizione del fronte",
            f"La {entering} ha {w['dominators_A']} dominatori in A. L’ultimo a uscire è la {leaving}."
            if w["dominators_A"] != "1" else f"La {leaving} è l’unica dominante della {entering} in A.",
            f"### Due carichi vicini\n\n{table}\n\n{note}\n\n"
            f"### Intervallo della {entering}\n\n{_window_text(w)}\n\n"
            "Questo confronto illustra quando riaprire l’analisi. Non registra una decisione di prodotto.",
            f"{WINDOWS}/sweep.csv")
        connect(key, f"LAYOUT-{entering}", "riesamina")
        connect(key, f"LAYOUT-{leaving}", "confronta")
        connect(key, "REPORT-WINDOWS", "rimanda a")
    for number in (341, 405, 921):
        connect("FAMILY-G1", f"REVIEW-{number}", "illustra")
    return nodes, edges
