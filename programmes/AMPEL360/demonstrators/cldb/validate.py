"""Executable validation. All mutations occur on temporary copies."""
import argparse
import json
import shutil
import sqlite3
import tempfile
from pathlib import Path
from contextlib import closing
from collections import Counter
from unittest.mock import patch
from concurrent.futures import ThreadPoolExecutor
import ages_cldb as a
import oracle

R=a.ROOT
def check(ok,desc):
    if not ok:
        raise AssertionError(desc)

def refused(job):
    try:
        job()
    except (sqlite3.DatabaseError,a.Hold,FileExistsError):
        return True
    return False

def rows(path,sql):
    with closing(a.connect(path,True)) as db:
        return [tuple(r) for r in db.execute(sql)]

def logical(path):
    with closing(a.connect(path,True)) as db:
        tables=[r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")]
        return a.fingerprint({t:sorted(a.canon(tuple(r)) for r in db.execute('SELECT * FROM '+t)) for t in tables})

def validate(tmp):
    checks=[]
    def test(name,ok):
        check(ok,name)
        checks.append(name)

    refs=R/'reference'
    files=[]
    for line in (refs/'SHA256.txt').read_text('utf-8-sig').splitlines():
        h,name=line.split('  ',1)
        file=R/'evidence'/name
        if not file.is_file():
            file=refs/name
        if file.is_file():
            check(a.sha(file.read_bytes())==h,'archive hash '+name)
            files.append(name)
    test('01 / archive subset has expected checksums', len(files)==11)
    check_ref=oracle.check(R/'evidence')
    test('02 / separate planar solver vs original responses and verdicts',
         check_ref['physical_responses']==2048 and check_ref['verdicts']==3072)
    base=tmp/'rebuilt.sqlite'
    ledger=[]
    solver=oracle.compute
    def counted(model,factor):
        ledger.append(factor)
        return solver(model,factor)
    with patch.object(oracle,'compute',counted):
        report=a.build(base)
    test('03 / exactly two solves for three scenarios',ledger==[1.0,1.15])
    test('04 / no overwrite of a previous build',refused(lambda:a.build(base)))
    test('05 / A and B share physics, A and C share criteria',
       rows(base,"""SELECT a.ctx=b.ctx,a.ctx<>c.ctx,a.rule_id=c.rule_id,a.rule_id<>b.rule_id,
              a.pop=b.pop AND b.pop=c.pop FROM evaluation a,evaluation b,evaluation c
              WHERE a.scenario='A' AND b.scenario='B' AND c.scenario='C'""")==[(1,1,1,1,1)])
    test('06 / 1,024 layouts, 2,048 responses, 3,072 assessments',
         [report['counts'][k] for k in ('candidate','response','assessment')]==[1024,2048,3072])
    snapshots={}
    for s in 'ABC':
        baseline=R/'evidence'/'results'/('verdict_'+s+'.jsonl')
        expected={r['idx']:(r['status'],r['reasons']) for r in map(json.loads,baseline.read_text().splitlines())}
        got={i:(status,json.loads(why)) for i,status,why in rows(base,
            "SELECT candidate_id,verdict,reasons FROM assessment WHERE scenario='"+s+"'")}
        check(got==expected,'per-ID verdicts and reasons for '+s)
        front=rows(base,"SELECT candidate_id,mass_g,tip_mm FROM bracket WHERE scenario='"+s+"' AND verdict='pareto' ORDER BY mass_g")
        check([r[0] for r in front]==check_ref['scenarios'][s]['front'],'ordered front '+s)
        snapshots[s]=dict(lightest=front[0][0],mass_g=front[0][1],tip_mm=front[0][2],front=[r[0] for r in front])
    test('07 / all per-ID verdicts, reasons and ordered fronts match the frozen archive',True)
    packages={}
    for s in 'BC':
        doc=a.review(base,s)
        packages[s]=doc
        historic=a.load(refs/('proposal_'+s+'.json'))['payload']['reactivated']
        reentered=[v for v in doc['payload']['subjects'] if v['reason']=='REACTIVATED']
        check(sorted(v['candidate_id'] for v in reentered)==sorted(t['id'] for t in historic),'reactivation set '+s)
        for v in reentered:
            old=next(t for t in historic if t['id']==v['candidate_id'])
            check(v['previous_front_dominators']==sorted(z['id'] for z in old['previous_dominators_on_front']),'witnesses')
    test('08 / six recovered designs and all prior front witnesses match both proposals',True)
    test('09 / C flags 19 losses of support in addition to five entrants',
         Counter(v['reason'] for v in packages['C']['payload']['subjects'])=={'REACTIVATED':5,'LOST_SUPPORT':19})
    test('10 / 869 has 11 dominators on front A and 21 among all feasible candidates',
         rows(base,"SELECT count(*),sum(a.verdict='pareto') FROM dominance d JOIN assessment a ON d.better=a.candidate_id AND d.scenario=a.scenario WHERE d.scenario='A' AND d.worse=869")==[(21,11)])
    test('11 / proposal only and no configuration or authority records',
         rows(base,"SELECT count(*) FROM proposal WHERE state='PROPOSED' AND write_back=0")==[(2,)] and
         all(not rows(base,'SELECT * FROM '+t) for t in ['configuration_ref','disposition_ref','transition_ref']))
    test('12 / repeat execution of same message does not mutate any table',
         (lambda before: a.apply(base,a.event('B'))['outcome']=='REPLAY' and logical(base)==before)(logical(base)))
    test('13 / clean rebuild matches packaged logical snapshot',
         logical(base)==logical(a.DB) and a.inspect(base)==a.inspect(a.DB))
    def copy(label):
        dest=tmp/(label+'.sqlite')
        shutil.copyfile(base,dest)
        return dest
    work=copy('events')
    msg=a.event('B')
    msg['change']['load_factor']=1.0
    msg['change']['stress_MPa']=140.0
    test('14 / equivalent numeric notation replays the original event',a.apply(work,msg)['outcome']=='REPLAY')
    msg['message_id']='second-transport'
    test('15 / new delivery ID cannot duplicate a proposal',
         a.apply(work,msg)['outcome']=='REPLAY' and rows(work,'SELECT count(*) FROM proposal')==[(2,)])
    msg=a.event('D')
    msg['message_id']=a.event('B')['message_id']
    test('16 / delivery ID collision',a.apply(work,msg).get('reason')=='MESSAGE_CONFLICT')
    for num,field,value,reason in [
            (17,'scope','21-20/G1','OUT_OF_SCOPE'),(18,'applicability','other','APPLICABILITY'),
            (19,'units',{'tip':'inch'},'UNIT_MISMATCH'),(20,'old_revision','obsolete','STALE_PARENT'),
            (21,'load_factor',1.20,'OUTSIDE_DELEGATION'),(22,'model_revision','G9','UNKNOWN_MODEL'),
            (23,'exclude',[1,1],'POPULATION'),(24,'stress_MPa',True,'OUTSIDE_DELEGATION')]:
        msg=a.event('D')
        msg['change'][field]=value
        test(f'{num} / {field} -> {reason}',a.apply(work,msg).get('reason')==reason)
    test('25 / access denied to an undelegated actor',
         a.apply(work,a.event('D'),role='guest').get('reason')=='ACCESS_DENIED')
    msg=a.event('D')
    del msg['change']['units']
    test('26 / incomplete event',a.apply(work,msg).get('reason')=='INVALID_FIELDS')
    bad=tmp/'broken.json'
    bad.write_text('{"message_id":"x","message_id":"y"}')
    test('27 / ambiguous JSON and unreadable events are held',
         a.receive(work,bad)['reason']=='MALFORMED_EVENT' and a.receive(work,tmp/'absent.json')['reason']=='UNREADABLE_EVENT')
    test('28 / failed gates have left no partial evaluations',
         rows(work,'SELECT count(*) FROM change_event')==[(3,)] and rows(work,'SELECT count(*) FROM proposal')==[(2,)])
    changed=tmp/'modified'
    for k,v in a.PROFILE.items():
        dest=changed/v[0]
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(R/v[0],dest)
    shutil.copyfile(R/'input_lock.json',changed/'input_lock.json')
    g=changed/'evidence/model.json'
    model=a.load(g)
    model['E_MPa']*=0.98
    g.write_text(a.canon(model))
    test('29 / unregistered modulus change blocks stale reuse',
         a.apply(work,a.event('D'),root=changed).get('reason')=='SOURCE_FINGERPRINT')
    g.unlink()
    test('30 / missing source blocks reassessment',
         a.apply(work,a.event('D'),root=changed).get('reason')=='MISSING_SOURCE')
    with patch.object(oracle,'compute',side_effect=AssertionError('unexpected fresh solve')):
        with ThreadPoolExecutor(max_workers=2) as pool:
            outcomes=sorted(pool.map(lambda _:a.apply(work,a.event('D'))['outcome'],range(2)))
        test('31 / simultaneous duplicate D deliveries',outcomes==['PROPOSED','REPLAY'])
        test('32 / D removes 597 and recovers 405 with no solve',
           rows(work,"SELECT candidate_id,reason FROM subject WHERE scenario='D' ORDER BY 1")==
           [(405,'REACTIVATED'),(597,'REMOVED')])
        e=a.apply(work,a.event('E'))
        test('33 / E raises a proposal even with no feasible candidate or entrant',
             e['feasible']==0 and e['outcome']=='PROPOSED' and
             rows(work,"SELECT reason,count(*) FROM subject WHERE scenario='E' GROUP BY reason")==[('LOST_SUPPORT',19)])
        f=a.apply(work,a.event('F'))
        test('34 / F records NO_ACTION when the original front is unchanged',
             f['outcome']=='NO_ACTION' and not rows(work,"SELECT * FROM proposal WHERE scenario='F'"))
        test('35 / repeated scan creates no further work',
             all(r['outcome']=='REPLAY' for r in a.scan(work,R/'events')))
    extras=a.inspect(work)
    test('36 / no extra physics or release records in D E F',
         extras['counts']['response']==2048 and extras['counts']['transition_ref']==0)
    pair={i:dict(tip=.1,stress=50,access=0,cost=7,mass=8) for i in range(2)}
    v,edges=a.evaluate(pair,[0,1],dict(tip_mm=.55,stress_MPa=140,max_access=0))
    test('37 / objective ties do not dominate',not edges and all(t[0]=='pareto' for t in v.values()))
    with closing(a.connect(work,True)) as db:
        test('38 / read-only interface refuses writes',refused(lambda:db.execute('CREATE TABLE bad(i)')))
    with closing(a.connect(work)) as db:
        test('39 / immutable assessments',refused(lambda:db.execute("UPDATE assessment SET verdict='pareto' WHERE scenario='A'")))
        test('40 / immutable responses',refused(lambda:db.execute('DELETE FROM response')))
        test('41 / external authority evidence mandatory',
             refused(lambda:db.execute("INSERT INTO disposition_ref VALUES('21-50/G1','C','solver','ACCEPT','x','y','z')")))
        db.execute('SAVEPOINT fk_probe')
        db.execute('DROP TRIGGER assessment_delete')
        db.execute("DELETE FROM assessment WHERE scenario='A' AND candidate_id=0")
        try:
            db.execute("""INSERT INTO assessment SELECT e.scope_id,'A',f.ctx,e.pop,0,'pareto','[]'
               FROM evaluation e,evaluation f WHERE e.scenario='A' AND f.scenario='C'""")
        except sqlite3.IntegrityError as exc:
            test('42 / cross-context response is rejected by foreign key', 'FOREIGN KEY' in str(exc))
        else:
            raise AssertionError('cross-context response accepted')
        db.execute('ROLLBACK TO fk_probe')
        db.execute('RELEASE fk_probe')
        test('43 / incorrect activation reason blocked',
             refused(lambda:db.execute("INSERT INTO subject VALUES('21-50/G1','B',700,'REACTIVATED')")))
        a.lock_authority(db)
        test('44 / AGES writer cannot register an authority',
             refused(lambda:db.execute("INSERT INTO source_revision VALUES('x','y','z',?,'AUTHORITY')",('a'*64,))))
        test('45 / AGES writer cannot insert transitions',refused(lambda:db.execute(
             "INSERT INTO transition_ref SELECT * FROM transition_ref WHERE 0")))
    corrupt=copy('corrupt')
    with closing(a.connect(corrupt)) as db:
        db.execute('DROP TRIGGER response_update')
        db.execute("UPDATE response SET measures=json_set(measures,'$.tip',0.001) WHERE candidate_id=341")
    test('46 / tampered cached quantity blocked before reassessment',
         a.apply(corrupt,a.event('D')).get('reason')=='CACHED_RESPONSE_MISMATCH')
    orphan=copy('orphan')
    with closing(a.connect(orphan)) as db:
        db.execute('DROP TRIGGER delivery_delete')
        db.execute("DELETE FROM delivery WHERE message_id='G1-delivery-B'")
    test('47 / event missing its delivery cannot be replayed as complete',
         a.apply(orphan,a.event('B')).get('reason')=='ORPHAN_EVENT')
    interrupted=copy('interrupted')
    msg=a.event('D')
    msg['change']['load_factor']=1.05
    with patch.object(oracle,'compute',side_effect=ArithmeticError('synthetic interruption')):
        error=a.apply(interrupted,msg)
    test('48 / failed solve rolls back all derived records except the hold reason',
         error['outcome']=='HOLD' and rows(interrupted,'SELECT count(*) FROM population')==[(1,)]
         and rows(interrupted,'SELECT count(*) FROM evaluation')==[(3,)])
    test('49 / retry after hold recovers exactly once',
         a.apply(interrupted,msg)['outcome']=='PROPOSED' and
         a.apply(interrupted,msg)['outcome']=='REPLAY')
    test('50 / original frozen database still identical',
         logical(base)==logical(a.DB) and rows(base,'PRAGMA integrity_check')==[('ok',)] and not rows(base,'PRAGMA foreign_key_check'))
    return dict(validation='PASS',protocol='CLDB-0.1.0 / AGES-21-50-001',tests_passed=len(checks),
                checks=checks,archive_files_checked=files,comparison=check_ref,base=report,
                results=snapshots,additional_scenarios=extras['scenarios'][3:],logical_digest=logical(base))

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--json',action='store_true')
    args=parser.parse_args()
    with tempfile.TemporaryDirectory() as folder:
        result=validate(Path(folder))
    if args.json:
        print(json.dumps(result,indent=2))
    else:
        print(result['validation'],result['tests_passed'],'checks')
        print('A/B/C',[(s['scenario'],s['feasible'],s['front']) for s in result['base']['scenarios']])
        print('D/E/F',[(s['scenario'],s['feasible'],s['front'],s['outcome']) for s in result['additional_scenarios']])
        print('Rebuild',result['logical_digest'])

