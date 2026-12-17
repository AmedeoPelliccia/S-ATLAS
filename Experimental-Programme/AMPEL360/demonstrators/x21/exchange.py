"""S-ATLAS X21 reference exchange. Strictly local, simulated, draft-only."""
from pathlib import Path
import argparse, csv, hashlib, io, json, sqlite3, tempfile
from contextlib import closing
from xml.etree import ElementTree as ET
import jsonschema
import comfort, dm, load_path

BASE=Path(__file__).resolve().parent
VERSION='S-ATLAS/X21/0.2.0'
def require(ok,reason):
    if not ok: raise ValueError(reason)
def sha(b):return hashlib.sha256(b).hexdigest()
def canonical(o):
    return json.dumps(o,sort_keys=True,separators=(',',':'),allow_nan=False)
def digest(o):return sha(canonical(o).encode())
def read(p):return json.loads(Path(p).read_text('utf-8-sig'))
def save(p,b):
    p.parent.mkdir(parents=True,exist_ok=True)
    require(not p.exists(),'TARGET_EXISTS')
    p.write_bytes(b)
def write(p,o):
    save(p,(json.dumps(o,sort_keys=True,indent=2,allow_nan=False)+'\n').encode())
def ref(k,b):return dict(ref=k,sha256=sha(b))
def contents(p):
    return {f.relative_to(p).as_posix():sha(f.read_bytes()) for f in sorted(p.rglob('*')) if f.is_file()}
SPEC=read(BASE/'exchange.schema.json')
jsonschema.Draft202012Validator.check_schema(SPEC)
CHECK=jsonschema.Draft202012Validator(SPEC)

def load_sources():
    lock=read(BASE/'input_lock.json')
    for k,h in lock.items():
        require(sha((BASE/k).read_bytes())==h,'SOURCE_DRIFT '+k)
    return {Path(k).stem:read(BASE/k) for k in lock if k.startswith('sources/')},lock

def envelope(kind,seq,series,msns,payload,parents,sources):
    route=next(x['properties'] for x in SPEC['oneOf'] if x['properties']['kind']['const']==kind)
    e=dict(contract=VERSION,id='X21-%03d'%seq,kind=kind,sender=route['sender']['const'],
        receiver=route['receiver']['const'],series=series,msns=msns,payload=payload,
        sources=sources,parents=[dict(id=z['id'],sha256=z['sha256']) for z in parents],
        simulation=True,publish=False,write_back=False)
    return {**e,'sha256':digest(e)}

def ingest(db,e,lock):
    """Transport integrity. Domain eligibility is checked separately before issue."""
    CHECK.validate(e)
    require(e['sha256']==digest({k:v for k,v in e.items() if k!='sha256'}),'HASH_MISMATCH')
    for src in e['sources']:
        require(lock.get(src['ref'])==src['sha256'] and
           read(BASE/src['ref'])['revision']==src['revision'],'STALE_REFERENCE')
    if e['kind']=='DRAFT_REQUEST':
        src,frozen=load_sources()
        require(frozen==lock,'LOCK_MISMATCH')
        load_path.check_request(e,src)
        approval=db.execute("SELECT id,body FROM event WHERE kind='DISPOSITION' AND series=?",(e['series'],)).fetchall()
        assessment=db.execute("SELECT id,body FROM event WHERE kind='ASSESSMENT' AND id=?",(e['payload']['assessment'],)).fetchall()
        require(len(approval)==1 and len(assessment)==1 and
            [r['id'] for r in e['parents']]==[approval[0][0],assessment[0][0]],'HOLD_DRAFT_PARENTS')
        verified=json.loads(assessment[0][1]);cm=json.loads(approval[0][1])
        require(verified['payload']['verdict']=='PASS' and verified['series']==e['series']
            and verified['msns']==e['msns']==cm['msns'] and cm['sources']==e['sources']
            and verified['payload']['stack']==cm['payload']['choice']==e['payload']['choice']
            and cm['payload']['record']==e['payload']['record'],'HOLD_DRAFT_EVIDENCE')
    prior=db.execute('SELECT sha256 FROM event WHERE id=?',(e['id'],)).fetchone()
    if prior:
        require(prior[0]==e['sha256'],'ID_CONFLICT')
        return 'REPLAY'
    db.execute('INSERT INTO event(id,sha256,kind,series,body) VALUES(?,?,?,?,?)',
         (e['id'],e['sha256'],e['kind'],e['series'],canonical(e)))
    return 'ACCEPT'

def static_gate(b,s,g):
    v=g['records'][str(s['layout_id'])]
    a=v['assessment'];r=v['evidence'];p=v['cldb_anchor'];z=r['values']
    require(s['baseline']==b['id'] and s['topic']==b['system'],'WRONG_BASE')
    m1,m2=s['modifications']
    require([m1['order'],m2['order']]==[1,2] and m2['requires']==m1['mod'] and
        m1['change']=='bracket' and m2['change']=='support' and
        m1['from_id']==b['predecessor']['bracket'] and m2['from_id']==b['predecessor']['support']
        and m1['to_id']==s['part_number'] and m2['to_id']==s['support_id'] and
        m1['layout']==s['layout_id'],'STACK_DEPENDENCY')
    require(a['idx']==p['candidate_id']==r['idx']==s['layout_id'] and
        a['scenario']==p['scenario']=='A' and a['bits']==r['bits'] and
        'G1-'+a['bits']==p['design_key'] and a['response']==r['key'] and
        r['spec']==g['context'] and p['scope_id']=='21-50/G1' and
        s['bracket_mass_g']==z['mass'] and a['status']==p['verdict']=='pareto' and
        not a['reasons'] and z['access']==0 and z['tip']<=g['rule']['tip_mm'] and
        z['stress']<=g['rule']['stress_MPa'],'STATIC_GATE')
    return p,r['bits'].count('1')

def eligible(rows,option):
    require(option['objective']=='MIN_FEASIBLE_BRACKET_MASS','UNSUPPORTED_OBJECTIVE')
    require(sorted(rows)==['STACK-I','STACK-L'],'POPULATION')
    feasible=sorted((k for k,v in rows.items() if v['verdict']=='PASS'),
        key=lambda k:(rows[k]['mass_g'],k))
    require(feasible,'NO_FEASIBLE_SOLUTION')
    return feasible

def authority(record,option,sources,rows):
    choices=eligible(rows,option)
    require(record and record.get('issuer')=='SIMULATED_CONFIGURATION_AUTHORITY'
        and record.get('simulation') is True and record.get('publish') is False
        and record.get('purpose')=='AUTHORISE_DRAFT_ONLY','HOLD_NO_AUTHORITY')
    require(record['scope']==option['series'] and record['msns']==option['msns'],'EFFECTIVITY')
    require(record['digest_set']=={Path(r['ref']).stem:r['sha256'] for r in sources},'STALE_AUTHORITY')
    require(record['choice']==choices[0] and record['rejected']==sorted(set(rows)-set(choices)),
        'DISPOSITION_CONFLICT')
    return choices[0]

def reactivate(db,current,stack_sha,rule_sha):
    saved=db.execute("SELECT * FROM latent WHERE stack_sha256=? AND rule_sha256=? AND interface<>?",
        (stack_sha,rule_sha,current['profile']['id'])).fetchall()
    require(len(saved)==1,'HOLD_REACTIVATION')
    prev=dict(saved[0])
    return dict(original=prev['id'],stack=prev['stack'],stack_sha256=prev['stack_sha256'],
        old_interface=prev['interface'],new_interface=current['profile']['id'],
        blocker=prev['blocker'],old_margin_m_s2=prev['margin_m_s2'],action='RECOMPUTE')

def verify_product_set(blobs,products):
    require(len(products)==len({p['SerialNo'] for p in products}),'OVERLAP')
    for p in products:
        chosen=dm.resolve(blobs,p['SerialNo'])
        for key,data in dm.branch(p).items():
            require(key in chosen and blobs[key]==data,'CROSS_SERIES')
    return {p['SerialNo']:dm.resolve(blobs,p['SerialNo']) for p in products}

def execute(out,db):
    src,lock=load_sources()
    db.row_factory=sqlite3.Row
    db.executescript((BASE/'projection.sql').read_text('utf-8-sig'))
    g=src['static'];b=src['baseline'];rule=src['comfort_requirement'];model=src['dynamics']
    stack={src['stack_'+k]['id']:src['stack_'+k] for k in 'LI'}
    events=[];report=[];products=[];history={};serial_sets={}
    previous_index=read(BASE/'prior.json')
    history_map={}
    path_log=[]
    package={dm.filename(dm.COMMON):dm.distribution()}
    common_hash=sha(package[dm.filename(dm.COMMON)])
    def source(name):
        key='sources/'+name+'.json'
        return dict(ref=key,revision=src[name]['revision'],sha256=lock[key])
    for step,series in enumerate(['STD','CUSTOM'],1):
        option=src['cabin_'+series];msns=option['msns'];profile=option['profile']
        require(option['series']==series and option['inherited_static']==g['id'],'CONTEXT')
        require(not set(msns).intersection(serial_sets),'OVERLAP')
        inputs=[source(key) for key in ('baseline','comfort_requirement','static','dynamics',
                                      'stack_L','stack_I','cabin_'+series,'catalog_'+series,'plm_'+series,'stress_'+series)]
        refs=inputs+[source('disposition_'+series)]
        def emit(kind,data,parents,links=None):
            e=envelope(kind,len(events)+1,series,msns,data,parents,links or inputs)
            require(ingest(db,e,lock)=='ACCEPT','SEQUENCE')
            events.append(e)
            return e
        change=emit('CHANGE',dict(request=option['request'],baseline=b['id'],interface=profile['id'],
            objective=option['objective']),[])
        trigger=None
        if series=='CUSTOM':
            data=reactivate(db,option,source('stack_L')['sha256'],digest(rule))
            prior=next(e for e in events if e['id']==data['original'])
            trigger=emit('REACTIVATION',data,[change,prior,disposition])
        rows={};assessments={};counts={}
        for sid,s in stack.items():
            anchor,counts[sid]=static_gate(b,s,g)
            r=comfort.assess(s,profile,rule,model)
            evidence='engineering/'+series+'_'+sid+'.json'
            write(out/evidence,r)
            rows[sid]=dict(stack=sid,stack_sha256=source('stack_'+sid[-1])['sha256'],
                interface=profile['id'],layout=s['layout_id'],design_key=anchor['design_key'],
                static_digest=anchor['digest'],context_sha256=r['context_sha256'],
                rule_sha256=r['requirement_sha256'],mass_g=s['bracket_mass_g'],verdict=r['verdict'],
                peak_m_s2=r['worst_upper_m_s2'],margin_m_s2=r['margin_m_s2'],frequency_hz=r['governing_hz'],
                failed=r['failed_points'],response=ref(evidence,(out/evidence).read_bytes()))
            predecessor=trigger if trigger and sid==trigger['payload']['stack'] else change
            assessments[sid]=emit('ASSESSMENT',rows[sid],[predecessor])
        feasible=eligible(rows,option)
        review=emit('REVIEW',dict(recommended=feasible[0],feasible=feasible,
            objective=option['objective']),list(assessments.values()))
        record=src.get('disposition_'+series)
        selected=authority(record,option,inputs,rows)
        disposition=emit('DISPOSITION',dict(record=record['id'],choice=selected,
            rejected=record['rejected'],purpose=record['purpose']),[review],refs)
        best=stack[selected];chosen=assessments[selected]
        require(chosen['payload']['verdict']=='PASS' and chosen['series']==series,'HOLD_FAIL')
        claim=load_path.resolve(src,series,selected)
        draft=emit('DRAFT_REQUEST',dict(record=record['id'],choice=selected,assessment=chosen['id'],
            part_number=best['part_number'],support=best['support_id'],interface=profile['id'],
            topics=b['scope'],state='DRAFT',load_path=claim),[disposition,chosen],refs)
        new_products=[dict(SerialNo=m,series=series,mountCode=best['support_id'],cabinConfig=profile['id'],
            part_number=best['part_number'],rib_count=counts[selected],load_path=draft['payload']['load_path']) for m in msns]
        products+=new_products
        old_detail=dm.filename(dm.dmc_for(series,'50'))
        history[old_detail]=(BASE/'prior'/old_detail).read_bytes()
        archived=[ref('csdb/history/'+old_detail,history[old_detail])]
        history_map['prior/'+old_detail]='csdb/history/'+old_detail
        if step==2:
            old=dm.filename(dm.PCT,'01')
            history[old]=package.pop(old)
            archived.append(ref('csdb/history/'+old,history[old]))
            history_map['csdb/current/'+old]='csdb/history/'+old
        retained=[ref('csdb/current/'+k,v) for k,v in sorted(package.items())]
        new=dm.branch(new_products[0])
        if step==1:new[dm.filename(dm.ACT)]=dm.act()
        new[dm.filename(dm.PCT,'%02d'%step)]=dm.pct(products,'%02d'%step)
        require(not package.keys() & new.keys(),'DMC_COLLISION')
        package.update(new)
        active=verify_product_set(package,products)
        require(all(active[sn]==prior_dms for sn,prior_dms in serial_sets.items()),'STD_REGRESSION')
        serial_sets=active
        created=[ref('csdb/current/'+k,v) for k,v in sorted(new.items())]
        receipt=emit('RECEIPT',dict(request=draft['id'],choice=selected,created=created,
            retained=retained,archived=archived,status='UNVERIFIED'),[draft],refs)
        detail=dm.filename(dm.dmc_for(series,'50'),'02')
        paragraphs=ET.fromstring(new[detail]).findall('./content/description/levelledPara[1]/para')
        require([p.text for p in paragraphs[2:]]==claim['sentences'],'DM_CLAIM_DRIFT')
        path_log.append(dict(profile=VERSION,series=series,msns=msns,assessment=chosen['id'],
            disposition=disposition['id'],draft_request=draft['id'],receipt=receipt['id'],
            bindings=[source(k+'_'+series) for k in ('catalog','plm','stress')],decision=claim,
            prior_dm=ref('csdb/history/'+old_detail,history[old_detail]),
            current_dm=ref('csdb/current/'+detail,new[detail]),
            claim_xpath='./content/description/levelledPara[1]/para[position() >= 3]'))
        for sid,row in rows.items():
            status='DRAFT' if sid==selected else ('REJECTED' if sid not in feasible else 'RESERVE')
            report.append(dict(series=series,msns=','.join(msns),assessment=assessments[sid]['id'],
                stack=sid,layout=row['layout'],mass_g=row['mass_g'],interface=profile['id'],
                peak_m_s2=row['peak_m_s2'],frequency_hz=row['frequency_hz'],margin_m_s2=row['margin_m_s2'],
                failed=row['failed'],verdict=row['verdict'],outcome=status,
                receipt=receipt['id'] if sid==selected else '',evidence=row['response']['ref']))
    require(sha(package[dm.filename(dm.COMMON)])==common_hash,'DISTRIBUTION_CHANGE')
    # Compare every output to the previous snapshot, allowing only the two targeted new work versions.
    replaced={dm.filename(dm.dmc_for(s,'50')) for s in ('STD','CUSTOM')}
    unchanged={k:v for k,v in previous_index['files'].items() if k not in replaced}
    require(len(unchanged)==5 and all(sha(package[k])==v for k,v in unchanged.items()),'UNRELATED_DM_DRIFT')
    require(all(sha(history[k])==previous_index['files'][k] for k in replaced),'ARCHIVE_DRIFT')
    write(out/'load_path_trace.json',dict(records=path_log,unchanged=unchanged))
    for label,group in [('current',package),('history',history)]:
        for name,value in group.items():save(out/'csdb'/label/name,value)
    write(out/'csdb'/'index.json',dict(series=products,applicable_descriptive_dms=serial_sets,
        unchanged_21_20=common_hash,issues=contents(out/'csdb'),release=False,
        historical_locations=history_map,
        external_brex=dm.DEFAULT))
    save(out/'events.jsonl',(''.join(canonical(e)+'\n' for e in events)).encode())
    f=io.StringIO(newline='')
    wr=csv.DictWriter(f,fieldnames=report[0].keys(),lineterminator='\n')
    wr.writeheader();wr.writerows(report)
    save(out/'trace.csv',f.getvalue().encode())
    require(db.execute('PRAGMA integrity_check').fetchone()[0]=='ok','INDEX_INTEGRITY')
    reopened=[dict(r) for r in db.execute('SELECT * FROM reactivation')]
    require(db.execute("SELECT count(*) FROM load_path_trace").fetchone()[0]==5,'NHA_TRACE')
    require(len(reopened)==1 and reopened[0]['new_verdict']=='PASS','REOPEN_TRACE')
    write(out/'summary.json',dict(contract=VERSION,simulated=True,events=len(events),cases=report,
        reactivation=reopened,release=False,points=4*len(rule['required_hz']),current_xml=len(package),
        historical_xml=len(history),msns=len(products)))

def build(target):
    target=Path(target).resolve()
    require(not target.exists(),'TARGET_EXISTS')
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        temp=Path(tmp)/'snapshot';temp.mkdir()
        with closing(sqlite3.connect(temp/'cldb.sqlite')) as db:
            with db:execute(temp,db)
        write(temp/'manifest.json',contents(temp))
        temp.rename(target)

def inspect(folder):
    folder=Path(folder).resolve()
    require(folder.is_dir(),'SNAPSHOT_MISSING')
    actual=contents(folder)
    actual.pop('manifest.json',None)
    require(actual==read(folder/'manifest.json'),'DAMAGED_SNAPSHOT')
    with tempfile.TemporaryDirectory() as td:
        tmp=Path(td)/'replay'
        build(tmp)
        expected=read(tmp/'manifest.json')
        require(set(actual)==set(expected) and all(actual[k]==expected[k] for k in actual
            if k!='cldb.sqlite'),'REPLAY_MISMATCH')
        def dump(p):
            with closing(sqlite3.connect((p/'cldb.sqlite').as_uri()+'?mode=ro',uri=True)) as db:
                require(db.execute('PRAGMA integrity_check').fetchone()[0]=='ok','INDEX_DAMAGED')
                return db.execute('SELECT seq,id,sha256,kind,series,body FROM event ORDER BY seq').fetchall(),db.execute(
                "SELECT type,name,sql FROM sqlite_master WHERE sql IS NOT NULL ORDER BY name").fetchall()
        require(dump(folder)==dump(tmp),'INDEX_DRIFT')
    return read(folder/'summary.json')

if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('action',choices=['build','verify'])
    cli.add_argument('folder',type=Path)
    opt=cli.parse_args()
    if opt.action=='build':build(opt.folder)
    print(json.dumps(inspect(opt.folder)['reactivation'],indent=2))

