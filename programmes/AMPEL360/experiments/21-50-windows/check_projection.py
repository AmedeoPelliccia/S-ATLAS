"""Replay the portable index directly against the included CLDB snapshot, read only."""
from pathlib import Path
import csv, json, sqlite3
from reactivate import BASE, digest, compile_index, check

db=BASE/'inputs'/'CLDB_21-50_v0.1.0.sqlite'
sha='7e9f526dbc0866cf5f1a722b15fd9a7af23fdd9ab202ffdce91ea2da76287c0b'
check(digest(db)==sha,'HOLD: different database snapshot')
conn=sqlite3.connect(db.resolve().as_uri()+'?mode=ro&immutable=1',uri=True)
try:
    conn.execute("PRAGMA query_only=ON")
    rows=list(conn.execute((BASE/'windows.sql').read_text('utf-8-sig')))
    pairs=set(conn.execute("SELECT better,worse FROM dominance WHERE scenario='A' AND scope_id='21-50/G1'"))
    direct=json.loads((BASE/'derived'/'dominance_A.json').read_text('utf-8-sig'))
    check(pairs=={(j,int(i)) for i,parents in direct.items() for j in parents},'different dominance relations')
    _,cuts=compile_index()
    check(len(cuts)==len(rows)==107,'window count')
    for i,lo,hi,n in rows:
        check((lo,hi)==cuts[i][:2] and n==len(direct[str(i)]),'bound '+str(i))
    with (BASE/'derived'/'sweep.csv').open(encoding='utf-8-sig',newline='') as stream:
        sweep=list(csv.DictReader(stream))
    check(len(sweep)==221,'sweep count')
    for r in sweep:
        f=float(r['factor'])
        check(1<=f<=1.15 and [i for i,lo,hi,n in rows if lo<f<=hi]==list(map(int,r['ids'].split())),'front '+str(f))
    check(digest(db)==sha,'source changed')
    print(json.dumps(dict(status='PASS',scope='21-50/G1',input_scenario='A',db_sha256=sha,open_mode='read-only',
        pairs=len(pairs),windows_tested=len(rows),fronts_tested=len(sweep),differences=0),indent=2))
finally:
    conn.close()

