"""Positive and negative controls for the offline profile."""
from pathlib import Path
from contextlib import closing
from copy import deepcopy
from tempfile import TemporaryDirectory
import json, sqlite3, shutil, sys, platform, math
from importlib.metadata import version
import audit_dm, dm, comfort, exchange as x
from jsonschema.exceptions import ValidationError

def run(snapshot):
    snap=Path(snapshot).resolve()
    src,lock=x.load_sources()
    results=[]
    def expect(name,predicate):
        if not predicate: raise AssertionError(name)
        results.append(name)
    def block(name,f,exc=ValueError,part=None):
        try:f()
        except exc as err:
            if part and part not in str(err):raise
            results.append(name)
        else:raise AssertionError('Expected rejection: '+name)
    case=x.inspect(snap)
    events=[json.loads(line) for line in (snap/'events.jsonl').read_text('utf8').splitlines()]
    expect('Replay from frozen sources matches archive',len(events)==case['events']==15)
    expect('All envelopes exclude release and write-back',all(not e['write_back'] and
        not e['publish'] and e['simulation'] for e in events))
    with closing(sqlite3.connect(':memory:')) as db:
        db.row_factory=sqlite3.Row
        db.executescript((x.BASE/'projection.sql').read_text('utf-8-sig'))
        block('Missing parent',lambda:x.ingest(db,events[1],lock),sqlite3.IntegrityError,'PARENT')
        expect('Validate and ingest all events',all(x.ingest(db,e,lock)=='ACCEPT' for e in events))
        expect('Same ID and digest replays once',all(x.ingest(db,e,lock)=='REPLAY' for e in events) and
            db.execute('SELECT count(*) FROM event').fetchone()[0]==15)
        def altered(e,**fields):
            u={**e,**fields}
            u.pop('sha256');u['sha256']=x.digest(u)
            return x.ingest(db,u,lock)
        block('ID collision',lambda:altered(events[0],msns=['006']),part='ID_CONFLICT')
        block('Payload changed after hashing',lambda:x.ingest(db,dict(events[0],msns=['001']),lock),part='HASH')
        block('Unknown message field',lambda:altered(events[0],override=True),ValidationError)
        block('CLDB cannot request an editorial draft',lambda:altered(events[5],sender='CLDB'),ValidationError)
        block('Publish escalation',lambda:altered(events[6],publish=True),ValidationError)
        block('Write-back escalation',lambda:altered(events[2],write_back=True),ValidationError)
        bad=deepcopy(events[0]['sources']);bad[0]['revision']='02'
        block('Stale source revision',lambda:altered(events[0],sources=bad),part='STALE_REFERENCE')
        block('Append-only index forbids UPDATE',lambda:db.execute("UPDATE event SET id='lost' WHERE seq=2"),
            sqlite3.IntegrityError,'APPEND_ONLY')
        block('Append-only index forbids DELETE',lambda:db.execute("DELETE FROM event WHERE seq=2"),
            sqlite3.IntegrityError,'APPEND_ONLY')
        block('REPLACE cannot overwrite evidence',lambda:db.execute('INSERT OR REPLACE INTO event SELECT * FROM event WHERE seq=2'),
            sqlite3.IntegrityError,'DUPLICATE')
        saved=[dict(r) for r in db.execute('SELECT * FROM latent')]
        expect('Original rejection still present',len(saved)==1 and saved[0]['id']=='X21-002'
               and saved[0]['failed']==16 and saved[0]['interface']=='CAB-STD')
        expected=events[8]['payload']
        def opening(opt=src['cabin_CUSTOM'],sha=saved[0]['stack_sha256'],rule=saved[0]['rule_sha256']):
            return x.reactivate(db,opt,sha,rule)
        expect('Retrieve exact latent assessment',opening()==expected)
        block('No reactivation on same interface',lambda:opening(opt=src['cabin_STD']),part='HOLD')
        block('Modified stack cannot inherit prior assessment',lambda:opening(sha='0'*64),part='HOLD')
        block('Changed rule cannot reuse same-rule route',lambda:opening(rule='0'*64),part='HOLD')
        expect('One linked re-evaluation',[dict(r) for r in db.execute('SELECT * FROM reactivation')]==case['reactivation'])
        expect('Only selected assessments occur in receipt links',
            [r[0] for r in db.execute('SELECT DISTINCT assessment FROM draft_trace ORDER BY assessment')]==['X21-003','X21-010'])
    r=src['comfort_requirement'];l=src['stack_L'];cab=src['cabin_STD']['profile']
    v=comfort.response(l,cab,src['dynamics'])
    block('Operating point missing',lambda:comfort.evaluate(dict(v,points=v['points'][:-1]),r),part='coverage')
    block('Wrong sensor',lambda:comfort.evaluate(dict(v,sensor='SEAT-X'),r),part='sensor')
    block('Wrong units',lambda:comfort.evaluate(dict(v,metric='g'),r),part='metric')
    block('Wrong excitation',lambda:comfort.evaluate(dict(v,force_rms_N=7.0),r),part='force')
    block('Stack operations reversed',lambda:x.static_gate(src['baseline'],
        dict(l,modifications=l['modifications'][::-1]),src['static']),part='DEPENDENCY')
    block('Stale static identity',lambda:x.static_gate(src['baseline'],dict(l,bracket_mass_g=1),src['static']),part='STATIC')
    limits=[.388123169,.157451465,.201951178,.046105523]
    for i,c in enumerate(case['cases']):
        res=x.read(snap/c['evidence']);which=c['series']+' '+c['stack']
        expect('Peak, coverage and equilibrium '+which,abs(c['peak_m_s2']-limits[i])<1e-8 and
            len(res['points'])==31 and max(t['relative_residual'] for t in res['points'])<1e-10
            and [t['frequency_hz'] for t in res['points'] if t['verdict']=='FAIL']==(list(range(45,61)) if i==0 else []))
    expect('Same stack and rule, new context',events[1]['payload']['stack_sha256']==events[9]['payload']['stack_sha256']
        and events[1]['payload']['rule_sha256']==events[9]['payload']['rule_sha256']
        and events[1]['payload']['context_sha256']!=events[9]['payload']['context_sha256'])
    rows={e['payload']['stack']:e['payload'] for e in events if e['series']=='STD' and e['kind']=='ASSESSMENT'}
    record=src['disposition_STD'];opt=src['cabin_STD']
    def grant(a):return x.authority(a,opt,events[0]['sources'],rows)
    block('Missing disposition',lambda:grant(None),part='HOLD')
    block('Stale evidence lock',lambda:grant(dict(record,digest_set={})),part='STALE_AUTHORITY')
    block('Wrong effectivity',lambda:grant(dict(record,msns=['004'])),part='EFFECTIVITY')
    block('Selecting a failed variant',lambda:grant(dict(record,choice='STACK-L')),part='CONFLICT')
    block('All candidates fail',lambda:x.eligible({k:dict(r,verdict='FAIL') for k,r in rows.items()},opt),part='NO_FEASIBLE')
    expect('Two draft requests and no latent leakage',
        [(e['series'],e['payload']['choice']) for e in events if e['kind']=='DRAFT_REQUEST']==[('STD','STACK-I'),('CUSTOM','STACK-L')])
    cs=snap/'csdb'
    index=x.read(cs/'index.json')
    pkg={p.name:p.read_bytes() for p in (cs/'current').glob('*.XML')}
    expect('All five serials resolve three descriptive DMs',
        len(index['series'])==5 and all(len(dm.resolve(pkg,p['SerialNo']))==3 for p in index['series']))
    block('Unknown MSN',lambda:dm.resolve(pkg,'006'),part='UNKNOWN_MSN')
    block('Duplicate assignment',lambda:x.verify_product_set(pkg,index['series']*2),part='OVERLAP')
    block('Predecessor PCT also active',lambda:dm.resolve({**pkg,dm.filename(dm.PCT):dm.pct(index['series'],'01')},'001'),part='PCT_COUNT')
    expect('Independent audit of identity, closure and effectivity',audit_dm.audit(cs)['result']=='PASS')
    expect('All receipts match current or historical bytes',all(x.sha((snap/index['historical_locations'].get(
        f['ref'],f['ref'])).read_bytes())==f['sha256'] for e in events if e['kind']=='RECEIPT'
        for field in ('created','retained','archived') for f in e['payload'][field]))
    with TemporaryDirectory() as td:
        tmp=Path(td)/'copy'
        shutil.copytree(snap,tmp)
        folder=tmp/'csdb'
        path=folder/'current'/dm.filename(dm.dmc_for('STD','50'),'02')
        original=path.read_bytes()
        for old,new,case_id in [(b'SIM-2150-682',b'SIM-2150-597','Part leak'),(b'unverified',b'firstVerification','Status drift'),
               (b'andOr="and"',b'andOr="or"','Applicability broadened')]:
            path.write_bytes(original.replace(old,new))
            block(case_id,lambda:audit_dm.audit(folder))
        block('File changed after issue',lambda:x.inspect(tmp),part='DAMAGED_SNAPSHOT')
        block('Existing target cannot be overwritten',lambda:x.build(tmp),part='TARGET_EXISTS')
    return dict(result='PASS',tests_passed=len(results),tests=results,python=platform.python_version(),
        sqlite=sqlite3.sqlite_version,jsonschema=version('jsonschema'),profile=x.VERSION)

if __name__=='__main__':
    data=run(sys.argv[1] if len(sys.argv)>1 else x.BASE/'output')
    print(json.dumps(data,indent=2))

