"""S-ATLAS 21 | Python 3.10+ | controlli di metadati sintetici, senza dipendenze."""
from pathlib import Path
import json
from copy import deepcopy

ROOT=Path(__file__).resolve().parent
def read(name):
    return json.loads((ROOT/name).read_text(encoding="utf-8-sig"))
def require(ok, msg):
    if not ok:
        raise ValueError(msg)
def conflicts(contract, record):
    """Nessuna conversione implicita. Il profilo pilota richiede uguaglianza esatta."""
    return sorted(k for k,v in contract.items() if k not in record or
                  type(record[k]) != type(v) or record[k] != v)
def impacted(nodes, edits):
    """Chiusura delle dipendenze esplicite, senza approvazione o scrittura sui dati."""
    require(edits <= nodes.keys(), "Radice sconosciuta")
    for n,parents in nodes.items():
        require(set(parents) <= nodes.keys(), "Riferimento assente in "+n)
    seen=set(edits)
    while True:
        more={n for n,parents in nodes.items() if seen.intersection(parents)}-seen
        if not more:
            return sorted(seen-edits)
        seen.update(more)
def run():
    data=read("dossier.json")
    cases=read("synthetic.json")
    subs=data["subsystems"]
    sns=["21-"+str(i).zfill(2) for i in range(0,100,10)]
    require([s["sns"] for s in subs]==sns and sorted(cases["records"])==sns,"Copertura SNS")
    require(len({x["id"] for x in data["sources"]})==len(data["sources"]),"Fonte duplicata")
    gaps=set()
    log=[]
    for s in subs:
        key=s["sns"]
        require([i["stage"] for i in s["links"]]==list("RDCPVQL"),key+" fasi")
        for i in s["links"]:
            require(i["id"] not in gaps and all(i.values()) and i["stage"] in data["stages"], key+" record")
            gaps.add(i["id"])
        t=s["test"]
        require(t["gap"] in {i["id"] for i in s["links"]},key+" gap")
        source=t["required"]
        field=t["field"]
        rec=cases["records"][key]
        require(not conflicts(source,rec),key+" positivo respinto")
        wrong=deepcopy(rec)
        wrong[field]=t["invalid"]
        missing=deepcopy(rec)
        del missing[field]
        require(conflicts(source,wrong)==[field],key+" alterazione ignorata")
        require(conflicts(source,missing)==[field],key+" assenza ignorata")
        log.append(f"{key} | {t['gap']} | {field} | coerente OK | alterato RESPINTO | assente RESPINTO")
    require(len(gaps)==70,"Conteggio dei passaggi")
    g=cases["impact"]
    affected=impacted(g["dependencies"],set(g["changed"]))
    require(affected==sorted(g["expected_review"]),"Impatto diverso dall'atteso")
    require(set(g["independent"])<=g["dependencies"].keys() and not set(affected).intersection(g["independent"]),"Falso positivo")
    log+=["21-50 | riesame = "+", ".join(affected),"Invariati = "+", ".join(g["independent"]),
          "OK | 10 SNS | 70 passaggi censiti | 30 controlli di record + 1 caso di propagazione",
          "Solo dati sintetici e regole locali. Nessuna validazione fisica, normativa o di interoperabilità."]
    return "\n".join(log)
if __name__=="__main__":
    print(run())
