"""AGES / CLDB v0.1.0. Local, event-driven synthetic screening. Python 3.10+."""
import argparse
import hashlib
import json
import math
import re
import sqlite3
from pathlib import Path
from contextlib import closing
import oracle

ROOT = Path(__file__).resolve().parent
SCHEMA = 'CLDB_schema_v0.1.0.sql'
DB = ROOT/'CLDB_21-50_v0.1.0.sqlite'
S = '21-50/G1'
N = 1024
PROFILE = {
    'model': ('evidence/model.json','G1','INPUT','PHYSICS'),
    'plan': ('evidence/plan.json','AGES-21-50-001','INPUT','TRIGGER'),
    'policy': ('evidence/policy.json','P1','POLICY','ACCESS'),
    'solver': ('oracle.py','0.1.0','ENGINE','PHYSICS'),
    'evaluator': ('ages_cldb.py','0.1.0','ENGINE','ASSESSMENT'),
    'schema': (SCHEMA,'0.1.0','ENGINE','PROFILE'),
}
COLUMNS = {'scope','applicability','scenario','parent','new_revision','old_revision',
           'tip_mm','stress_MPa','load_factor','model_revision','units','exclude'}
PROTECTED = {'transition_ref','disposition_ref','configuration_ref','source_revision',
             'dependency','scope','candidate'}
class Hold(ValueError):
    pass

def require(test, message):
    if not test:
        raise Hold(message)

def sha(b):
    return hashlib.sha256(b).hexdigest()

def canon(obj):
    return json.dumps(obj, sort_keys=True, separators=(',',':'), allow_nan=False)

def fingerprint(obj):
    return sha(canon(obj).encode())

def load(path):
    def unique(pairs):
        d = dict(pairs)
        require(len(d)==len(pairs), 'DUPLICATE_JSON_FIELD')
        return d
    return json.loads(Path(path).read_text('utf-8-sig'),object_pairs_hook=unique,
                      parse_constant=lambda _: require(False,'NON_FINITE'))

def event(label,root=ROOT):
    return load(root/'events'/(label+'.json'))

def connect(path,readonly=False):
    uri = Path(path).resolve().as_uri() + ('?mode=ro' if readonly else '?mode=rw')
    db = sqlite3.connect(uri,uri=True,isolation_level=None,timeout=10)
    db.row_factory = sqlite3.Row
    db.execute('PRAGMA foreign_keys=ON')
    db.execute('PRAGMA recursive_triggers=ON')
    if readonly:
        db.execute('PRAGMA query_only=ON')
    return db

def lock_authority(db):
    def guard(action, arg1, arg2, database, trigger):
        if action in (sqlite3.SQLITE_UPDATE,sqlite3.SQLITE_DELETE,sqlite3.SQLITE_ATTACH,sqlite3.SQLITE_DETACH):
            return sqlite3.SQLITE_DENY
        if action==sqlite3.SQLITE_INSERT and arg1 in PROTECTED:
            return sqlite3.SQLITE_DENY
        return sqlite3.SQLITE_OK
    db.set_authorizer(guard)

def manifest(root):
    return {k:sha((root/v[0]).read_bytes()) for k,v in PROFILE.items()}

def evidence(db,root):
    expected = load(root/'input_lock.json')
    require(expected==manifest(root),'SOURCE_FINGERPRINT')
    stored = {r['ref']:r['sha256'] for r in db.execute('SELECT * FROM source_revision')}
    require(stored==expected,'REGISTRY_CONFLICT')
    deps = {(r[0],r[1]) for r in db.execute('SELECT ref,purpose FROM dependency WHERE scope_id=?',(S,))}
    require(deps=={(k,v[3]) for k,v in PROFILE.items()},'DEPENDENCY_GAP')
    return expected,load(root/PROFILE['policy'][0])

def bit_string(i):
    return f'{i:010b}'[::-1]

def initialise(path,root=ROOT):
    path = Path(path)
    require(manifest(root)==load(root/'input_lock.json'),'SOURCE_FINGERPRINT')
    # Exclusive creation protects archived and user-supplied files.
    with path.open('xb'):
        pass
    with closing(connect(path)) as db:
        db.executescript((root/SCHEMA).read_text('utf-8-sig'))
        policy = load(root/PROFILE['policy'][0])
        seals = manifest(root)
        db.execute('BEGIN IMMEDIATE')
        db.execute('INSERT INTO scope VALUES(?,?,?,?,?)',
                   (S,'SYN-PACK-BRACKET','21-50',policy['applicability'],policy['reviewer']))
        for ref,(uri,rev,role,why) in PROFILE.items():
            db.execute('INSERT INTO source_revision VALUES(?,?,?,?,?)',(ref,uri,rev,seals[ref],role))
            db.execute('INSERT INTO dependency VALUES(?,?,?)',(S,ref,why))
        db.executemany('INSERT INTO candidate VALUES(?,?,?,?)',
            [(S,i,'G1-'+bit_string(i),canon({'ribs_R01_first':bit_string(i)})) for i in range(N)])
        db.commit()

def check_change(db,p,policy,role,root):
    require(role==policy['reader'],'ACCESS_DENIED')
    require(isinstance(p,dict) and set(p)==COLUMNS,'INVALID_FIELDS')
    require(p['scope']==policy['scope']==S,'OUT_OF_SCOPE')
    require(p['applicability']==policy['applicability'],'APPLICABILITY')
    require(p['model_revision']==policy['model_revision'],'UNKNOWN_MODEL')
    require(p['units']==policy['units'],'UNIT_MISMATCH')
    for k in ('scenario','new_revision'):
        require(isinstance(p[k],str) and re.fullmatch('[A-Za-z0-9._-]{1,60}',p[k]),'IDENTIFIER')
    for k,(lo,hi) in policy['limits'].items():
        v=p[k]
        require(type(v) in (float,int) and lo<=v<=hi and math.isfinite(v),'OUTSIDE_DELEGATION')
    ex=p['exclude']
    require(isinstance(ex,list) and all(type(i)==int and 0<=i<N for i in ex)
            and sorted(set(ex))==ex and len(ex)<N,'POPULATION')
    require(N<=policy['max_layouts'],'BUDGET')
    base = load(root/'evidence/plan.json')['scenarios']
    if p['scenario'] in base:
        require(all(p[k]==v for k,v in base[p['scenario']].items()) and not ex
                and p['new_revision']=='G1-'+p['scenario']
                and p['parent']==(None if p['scenario']=='A' else 'A'),'STUDY_CONFLICT')
    if p['parent'] is None:
        require(p['scenario']=='A' and p['old_revision'] is None,'ROOT_NOT_AUTHORISED')
        return None
    require(isinstance(p['parent'],str) and isinstance(p['old_revision'],str),'BAD_PARENT')
    old=db.execute('SELECT payload,new_revision FROM change_event WHERE scope_id=? AND scenario=?',
                   (S,p['parent'])).fetchone()
    require(old and old['new_revision']==p['old_revision'],'STALE_PARENT')
    return json.loads(old['payload'])

def criteria_for(p,policy,seals):
    # The physical load factor cannot enter this key. Population has its own identity.
    return {'tip_mm':float(p['tip_mm']),'stress_MPa':float(p['stress_MPa']),'max_access':0,
            'objectives':policy['objectives'],'evaluator':seals['evaluator']}

def physical_key(p,seals):
    inputs={'model':seals['model'],'solver':seals['solver'],'load_factor':float(p['load_factor']),
            'units':p['units'],'applicability':p['applicability'],'scope':S}
    return fingerprint(inputs),inputs

def decode_responses(db,ctx):
    result={}
    for r in db.execute('SELECT candidate_id,measures,digest FROM response WHERE scope_id=? AND ctx=?',(S,ctx)):
        i,measures,digest=r
        record=json.loads(measures)
        require(digest==fingerprint([S,ctx,i,record]),'CACHED_RESPONSE_MISMATCH')
        result[i]=record
    require(set(result)==set(range(N)),'INCOMPLETE_RESPONSES')
    return result

def get_responses(db,p,ctx,inputs,root,policy):
    if db.execute('SELECT 1 FROM physical_context WHERE scope_id=? AND ctx=?',(S,ctx)).fetchone():
        return 'REUSE',decode_responses(db,ctx)
    require(policy['allow_compute'] is True,'SOLVE_NOT_AUTHORISED')
    model=load(root/PROFILE['model'][0])
    data=oracle.compute(model,float(p['load_factor']))
    require(set(data)==set(range(N)),'INCOMPLETE_RUN')
    for r in data.values():
        require(set(r)=={'mass','tip','cost','stress','access'} and
                all(math.isfinite(x) and x>=0 for x in r.values()),'INVALID_METRIC')
    db.execute('INSERT INTO physical_context VALUES(?,?,?,?,?,?)',
               (S,ctx,'model','solver',canon(inputs),canon(p['units'])))
    db.executemany('INSERT INTO response VALUES(?,?,?,?,?)',
        [(S,ctx,i,canon(v),fingerprint([S,ctx,i,v])) for i,v in data.items()])
    return 'SOLVE',data

def dominates(a,b):
    return a['mass']<=b['mass'] and a['cost']<=b['cost'] and (
        a['mass']<b['mass'] or a['cost']<b['cost'])

def evaluate(rows,ids,criteria):
    failures={}
    for i in ids:
        v=rows[i]
        failures[i]=[tag for tag,z in [('displacement',v['tip']>criteria['tip_mm']),
            ('nominal_stress',v['stress']>criteria['stress_MPa']),
            ('access',v['access']>criteria['max_access'])] if z]
    ok=[i for i in ids if not failures[i]]
    links=[(i,j) for i in ok for j in ok if dominates(rows[i],rows[j])]
    beaten={j for i,j in links}
    verdicts={i:('reject' if failures[i] else 'dominated' if i in beaten else 'pareto',failures[i])
              for i in ids}
    return verdicts,links

def check_index(db,policy,seals):
    """Check all stored contexts and assessments before reading or extending a snapshot."""
    require(db.execute('PRAGMA integrity_check').fetchone()[0]=='ok' and
            not db.execute('PRAGMA foreign_key_check').fetchall(),'DATABASE_INTEGRITY')
    layout=[tuple(r) for r in db.execute('SELECT candidate_id,design_key,definition FROM candidate ORDER BY 1')]
    require(layout==[(i,'G1-'+bit_string(i),canon({'ribs_R01_first':bit_string(i)})) for i in range(N)],
            'CANDIDATE_MISMATCH')
    require(not db.execute("""SELECT 1 FROM change_event c LEFT JOIN evaluation e USING(event_key)
        WHERE e.event_key IS NULL OR NOT EXISTS (SELECT 1 FROM delivery d WHERE d.event_key=c.event_key)
        LIMIT 1""").fetchone(),'ORPHAN_EVENT')
    require(not db.execute("""SELECT 1 FROM population p WHERE n<>(
         SELECT count(*) FROM member m WHERE m.scope_id=p.scope_id AND m.pop=p.pop)""").fetchone(),'POPULATION_SIZE')
    require(not db.execute("""SELECT 1 FROM evaluation e WHERE
        (e.outcome='PROPOSED')<>EXISTS(SELECT 1 FROM proposal p WHERE p.scope_id=e.scope_id
        AND p.scenario=e.scenario)""").fetchone(),'PROPOSAL_LINK')
    cache={}
    for e in db.execute('SELECT * FROM change_event JOIN evaluation USING(scope_id,scenario,event_key)'):
        p=json.loads(e['payload'])
        require(fingerprint(p)==e['event_key'] and p['parent']==e['parent'] and p['scenario']==e['scenario']
                and p['new_revision']==e['new_revision'],'EVENT_MISMATCH')
        key,inputs=physical_key(p,seals)
        c=db.execute('SELECT inputs,units FROM physical_context WHERE scope_id=? AND ctx=?',(S,key)).fetchone()
        require(key==e['ctx'] and c and tuple(c)==(canon(inputs),canon(p['units'])),'CONTEXT_MISMATCH')
        if key not in cache:
            cache[key]=decode_responses(db,key)
        rule=criteria_for(p,policy,seals)
        rid=fingerprint(rule)
        require(rid==e['rule_id'] and db.execute('SELECT criteria FROM assessment_rule WHERE rule_id=?',
                 (rid,)).fetchone()[0]==canon(rule),'RULE_MISMATCH')
        ids=sorted(set(range(N))-set(p['exclude']))
        require(fingerprint(ids)==e['pop'] and ids==[r[0] for r in db.execute(
             'SELECT candidate_id FROM member WHERE scope_id=? AND pop=? ORDER BY 1',(S,e['pop']))],'POPULATION_MISMATCH')
        verdicts,witness=evaluate(cache[key],ids,rule)
        old={i:(v,json.loads(f)) for i,v,f in db.execute(
             'SELECT candidate_id,verdict,reasons FROM assessment WHERE scope_id=? AND scenario=?',(S,e['scenario']))}
        require(old==verdicts,'ASSESSMENT_MISMATCH')
        require(set(witness)=={tuple(w) for w in db.execute(
            'SELECT better,worse FROM dominance WHERE scope_id=? AND scenario=?',(S,e['scenario']))},'WITNESS_MISMATCH')
    actual={tuple(r) for r in db.execute('SELECT scope_id,scenario,candidate_id,reason FROM subject')}
    expected={tuple(r) for r in db.execute('SELECT scope_id,scenario,candidate_id,reason FROM change_set WHERE reason IS NOT NULL')}
    require(actual==expected,'PROPOSAL_MISMATCH')

def project(db,p,old,key,mid,policy,seals,root):
    label=p['scenario']
    require(not db.execute('SELECT 1 FROM change_event WHERE scope_id=? AND (scenario=? OR new_revision=?)',
                          (S,label,p['new_revision'])).fetchone(),'REVISION_CONFLICT')
    ids=sorted(set(range(N))-set(p['exclude']))
    pop=fingerprint(ids)
    if not db.execute('SELECT 1 FROM population WHERE scope_id=? AND pop=?',(S,pop)).fetchone():
        db.execute('INSERT INTO population VALUES(?,?,?)',(S,pop,len(ids)))
        db.executemany('INSERT INTO member VALUES(?,?,?)',[(S,pop,i) for i in ids])
    rule=criteria_for(p,policy,seals)
    rid=fingerprint(rule)
    if not db.execute('SELECT 1 FROM assessment_rule WHERE scope_id=? AND rule_id=?',(S,rid)).fetchone():
        db.execute('INSERT INTO assessment_rule VALUES(?,?,?,?)',(S,rid,canon(rule),'evaluator'))
    ctx,inputs=physical_key(p,seals)
    run,rows=get_responses(db,p,ctx,inputs,root,policy)
    verdicts,links=evaluate(rows,ids,rule)
    previous={i for i, in db.execute(
        "SELECT candidate_id FROM assessment WHERE scope_id=? AND scenario=? AND verdict='pareto'",(S,p['parent']))}
    current={i for i,(status,_) in verdicts.items() if status=='pareto'}
    delta={k:[old[k],p[k]] for k in ('tip_mm','stress_MPa','load_factor','exclude') if old and old[k]!=p[k]}
    if not old:
        outcome,why='REFERENCE','Initial analytical reference only'
    elif previous!=current:
        outcome,why='PROPOSED',f'Front gained {len(current-previous)}, lost {len(previous-current)}. Review required.'
    else:
        outcome,why='NO_ACTION','Same front membership. Recorded changed assessments for this screening policy.'
    db.execute('INSERT INTO change_event VALUES(?,?,?,?,?,?,?,?)',
               (key,S,label,p['parent'],p['old_revision'],p['new_revision'],canon(p),canon(delta)))
    db.execute('INSERT INTO delivery VALUES(?,?)',(mid,key))
    db.execute('INSERT INTO evaluation VALUES(?,?,?,?,?,?,?,?,?)',(S,label,key,ctx,rid,pop,run,outcome,why))
    db.executemany('INSERT INTO assessment VALUES(?,?,?,?,?,?,?)',
                   [(S,label,ctx,pop,i,v,canon(f)) for i,(v,f) in verdicts.items()])
    db.executemany('INSERT INTO dominance VALUES(?,?,?,?)',[(S,label,i,j) for i,j in links])
    if outcome=='PROPOSED':
        pid=fingerprint([key,ctx,rid,pop,sorted(current),sorted(previous)])
        db.execute('INSERT INTO proposal VALUES(?,?,?,?,?,0)',(S,label,pid,policy['reviewer'],'PROPOSED'))
        db.execute('''INSERT INTO subject SELECT scope_id,scenario,candidate_id,reason
                      FROM change_set WHERE scope_id=? AND scenario=? AND reason IS NOT NULL''',(S,label))
    return dict(db.execute('SELECT * FROM scenario_summary WHERE scope_id=? AND scenario=?',(S,label)).fetchone())

def apply(path,msg,root=ROOT,role='AGES_ANALYSIS'):
    """One local transaction per event. A retry of the same facts cannot duplicate findings."""
    mid=msg.get('message_id') if isinstance(msg,dict) else None
    p=msg.get('change') if isinstance(msg,dict) else None
    # Normalize numeric notation while keeping booleans invalid.
    if isinstance(p,dict):
        p=p.copy()
        for name in ('tip_mm','stress_MPa','load_factor'):
            if type(p.get(name)) in (int,float) and abs(p[name])<1e10:
                p[name]=float(p[name])
    key=sha(json.dumps(p,sort_keys=True,separators=(',',':')).encode())
    with closing(connect(path)) as db:
        lock_authority(db)
        db.execute('BEGIN IMMEDIATE')
        db.execute('SAVEPOINT assessment_work')
        try:
            require(isinstance(mid,str) and re.fullmatch('[A-Za-z0-9._-]{1,100}',mid)
                    and set(msg)=={'message_id','change'},'BAD_ENVELOPE')
            seals,policy=evidence(db,root)
            old=check_change(db,p,policy,role,root)
            check_index(db,policy,seals)
            linked=db.execute('SELECT event_key FROM delivery WHERE message_id=?',(mid,)).fetchone()
            require(not linked or linked[0]==key,'MESSAGE_CONFLICT')
            if db.execute('SELECT 1 FROM change_event WHERE event_key=?',(key,)).fetchone():
                if not linked:
                    db.execute('INSERT INTO delivery VALUES(?,?)',(mid,key))
                result={'scenario':p['scenario'],'outcome':'REPLAY','event':key}
            else:
                result=project(db,p,old,key,mid,policy,seals,root)
            # A changed source during execution must invalidate even an otherwise valid run.
            evidence(db,root)
            db.commit()
            return result
        except (Hold,OSError,ArithmeticError,ValueError,TypeError,KeyError,sqlite3.IntegrityError,RuntimeError) as err:
            db.execute('ROLLBACK TO assessment_work')
            reason=str(err) if isinstance(err,Hold) else ('MISSING_SOURCE' if isinstance(err,OSError) else 'INVALID_EVIDENCE_OR_RUN')
            state='OUT_OF_SCOPE' if reason=='OUT_OF_SCOPE' else 'HOLD'
            logged=mid if isinstance(mid,str) and re.fullmatch('[A-Za-z0-9._-]{1,100}',mid) else 'unknown'
            db.execute('INSERT OR IGNORE INTO gate_log VALUES(?,?,?,?,?)',
                       (fingerprint([logged,key,reason]),logged,key,state,reason))
            db.commit()
            return {'outcome':state,'reason':reason}

def build(path,root=ROOT):
    initialise(path,root)
    for label in 'ABC':
        result=apply(path,event(label,root),root)
        require(result['outcome'] in ('PROPOSED','REFERENCE'),str(result))
    return inspect(path,root=root)

def inspect(path,layout=None,root=ROOT):
    with closing(connect(path,True)) as db:
        seals,policy=evidence(db,root)
        check_index(db,policy,seals)
        if layout is not None:
            rows=[dict(r) for r in db.execute('SELECT * FROM bracket WHERE candidate_id=? ORDER BY scenario',(layout,))]
            for r in rows:
                r['front_dominators']=[v[0] for v in db.execute(
                    """SELECT d.better FROM dominance d JOIN assessment a
                    ON a.scope_id=d.scope_id AND a.scenario=d.scenario AND a.candidate_id=d.better
                    WHERE d.worse=? AND d.scenario=? AND a.verdict='pareto' ORDER BY 1""",(layout,r['scenario']))]
            return rows
        return dict(scenarios=[dict(r) for r in db.execute('SELECT * FROM scenario_summary ORDER BY scenario')],
                    review=[dict(r) for r in db.execute('SELECT scenario,reason,count(*) AS n FROM review_queue GROUP BY 1,2 ORDER BY 1,2')],
                    counts={t:db.execute('SELECT count(*) FROM '+t).fetchone()[0] for t in
                      ('candidate','physical_context','assessment_rule','population','response','assessment',
                       'dominance','proposal','disposition_ref','transition_ref','gate_log')})

def receive(path,filename):
    """Parse an external notification without accepting duplicate JSON fields."""
    try:
        msg=load(filename)
    except (ValueError,OSError) as exc:
        reason='UNREADABLE_EVENT' if isinstance(exc,OSError) else 'MALFORMED_EVENT'
        try:
            raw=sha(Path(filename).read_bytes())
        except OSError:
            raw=sha(str(filename).encode())
        with closing(connect(path)) as db:
            lock_authority(db)
            db.execute("INSERT OR IGNORE INTO gate_log VALUES(?,?,?,?,?)",
                       (fingerprint(['invalid',raw,reason]),'unparsed',raw,'HOLD',reason))
        return dict(outcome='HOLD',reason=reason)
    return apply(path,msg)

def scan(path,folder):
    """One deterministic pass over a local inbox. Replay is safe on the next pass."""
    folder=Path(folder)
    require(folder.is_dir(),'MISSING_INBOX')
    items=sorted(folder.glob('*.json'))
    require(items,'EMPTY_INBOX')
    return [dict(file=f.name,**receive(path,f)) for f in items]

def review(path,scenario):
    with closing(connect(path,True)) as db:
        seals,policy=evidence(db,ROOT)
        check_index(db,policy,seals)
        head=db.execute("""SELECT p.*,e.parent,e.delta,e.event_key,e.new_revision,
             e.old_revision,v.rationale FROM proposal p JOIN change_event e USING(scope_id,scenario)
             JOIN evaluation v USING(scope_id,scenario,event_key)
             WHERE p.scope_id=? AND p.scenario=?""",(S,scenario)).fetchone()
        require(head,'NO_PROPOSAL')
        body=dict(head)
        body['delta']=json.loads(body['delta'])
        body['sources']=seals
        body['subjects']=[]
        for i,reason in db.execute('SELECT candidate_id,reason FROM subject WHERE scope_id=? AND scenario=? ORDER BY candidate_id',(S,scenario)):
            pair={}
            for label,k in [('before',head['parent']),('after',scenario)]:
                row=db.execute("""SELECT verdict,reasons,measures,digest,ctx,rule_id,pop FROM trace
                        WHERE scope_id=? AND scenario=? AND candidate_id=?""",(S,k,i)).fetchone()
                pair[label]=dict(row) if row else None
                if row:
                    for col in ('reasons','measures'):
                        pair[label][col]=json.loads(row[col])
            witnesses=[r[0] for r in db.execute("""SELECT d.better FROM dominance d JOIN assessment a
                    ON a.scope_id=d.scope_id AND a.scenario=d.scenario AND a.candidate_id=d.better
                    WHERE d.worse=? AND d.scenario=? AND a.verdict='pareto' ORDER BY 1""",(i,head['parent']))]
            body['subjects'].append(dict(candidate_id=i,reason=reason,previous_front_dominators=witnesses,**pair))
        return {'payload':body,'sha256':fingerprint(body)}

if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('action',choices=['build','inspect','history','apply','scan','review'])
    cli.add_argument('--db',type=Path)
    cli.add_argument('--id',type=int,default=869)
    cli.add_argument('--event',type=Path)
    cli.add_argument('--folder',type=Path)
    cli.add_argument('--scenario',default='C')
    a=cli.parse_args()
    if __debug__ is False:
        cli.error('Use the standard Python interpreter without -O.')
    if a.action=='build':
        if not a.db: cli.error('Specify --db NEW.sqlite')
        out=build(a.db)
    elif a.action in ('apply','scan'):
        if not a.db or a.db.resolve()==DB.resolve() or (DB.exists() and a.db.exists() and a.db.samefile(DB)):
            cli.error('Supply a separate --db WORKING_COPY.sqlite')
        if a.action=='apply' and a.event:
            out=receive(a.db,a.event)
        elif a.action=='scan' and a.folder:
            out=scan(a.db,a.folder)
        else:
            cli.error('Use --event with apply or --folder with scan.')
    elif a.action=='review':
        out=review(a.db or DB,a.scenario)
    else:
        out=inspect(a.db or DB,a.id if a.action=='history' else None)
    print(json.dumps(out,indent=2))
    if any(isinstance(i,dict) and i.get('outcome')=='HOLD' for i in (out if isinstance(out,list) else [out])):
        raise SystemExit(2)

