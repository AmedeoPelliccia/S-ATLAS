"""S-ATLAS 21 | Python 3.10+ | synthetic metadata checks using the standard library."""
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
    """The pilot profile requires an exact match without implicit conversions."""
    return sorted(k for k,v in contract.items() if k not in record or
                  type(record[k]) != type(v) or record[k] != v)
def impacted(nodes, edits):
    """Follow explicit dependencies without approving or changing any records."""
    require(edits <= nodes.keys(), "Unknown starting node")
    for n,parents in nodes.items():
        require(set(parents) <= nodes.keys(), "Missing reference in "+n)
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
    require([s["sns"] for s in subs]==sns and sorted(cases["records"])==sns,"SNS coverage")
    require(len({x["id"] for x in data["sources"]})==len(data["sources"]),"Duplicate source")
    gaps=set()
    log=[]
    for s in subs:
        key=s["sns"]
        require([i["stage"] for i in s["links"]]==list("RDCPVQL"),key+" stages")
        for i in s["links"]:
            require(i["id"] not in gaps and all(i.values()) and i["stage"] in data["stages"], key+" record")
            gaps.add(i["id"])
        t=s["test"]
        require(t["gap"] in {i["id"] for i in s["links"]},key+" gap")
        source=t["required"]
        field=t["field"]
        rec=cases["records"][key]
        require(not conflicts(source,rec),key+" valid record rejected")
        wrong=deepcopy(rec)
        wrong[field]=t["invalid"]
        missing=deepcopy(rec)
        del missing[field]
        require(conflicts(source,wrong)==[field],key+" changed field missed")
        require(conflicts(source,missing)==[field],key+" missing field missed")
        log.append(f"{key} | {t['gap']} | {field} | valid OK | modified REJECTED | missing REJECTED")
    require(len(gaps)==70,"Handoff count")
    g=cases["impact"]
    affected=impacted(g["dependencies"],set(g["changed"]))
    require(affected==sorted(g["expected_review"]),"Unexpected change impact")
    require(set(g["independent"])<=g["dependencies"].keys() and not set(affected).intersection(g["independent"]),"False positive")
    log+=["21-50 | review = "+", ".join(affected),"Unchanged = "+", ".join(g["independent"]),
          "OK | 10 SNS | 70 handoffs identified | 30 record checks + 1 change propagation case",
          "Synthetic data and local rules only. No validation of physics, regulatory compliance or interoperability."]
    return "\n".join(log)
if __name__=="__main__":
    print(run())
