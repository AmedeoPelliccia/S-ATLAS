"""Reproduce the two branches, source faults and tampered requests with synthetic inputs."""
from pathlib import Path
from copy import deepcopy
from contextlib import closing
from tempfile import TemporaryDirectory
import hashlib, json, sqlite3, sys
import xml.etree.ElementTree as ET
import exchange as x
import load_path as lp

def run(folder):
    folder=Path(folder)
    src,lock=x.load_sources()
    results=[]
    def record(name,test):
        if not test: raise AssertionError(name)
        results.append(dict(test=name,observed='AS_EXPECTED'))
    def reject(name,fn,code):
        try:fn()
        except ValueError as err:
            if str(err)!=code:raise
            results.append(dict(test=name,observed=str(err)))
        else:raise AssertionError(name)
    expectations={'STD':('STACK-I','NHA','FRM-2150-01','FRM-2150-01'),
        'CUSTOM':('STACK-L','NAMED_RECEIVER','ASSY-2150-02','XBM-5300-02')}
    trace=x.read(folder/'load_path_trace.json')
    for s,(choice,mode,assembly,target) in expectations.items():
        c=lp.resolve(src,s,choice)
        record(s+' relationship and text selection',
               (c['mode'],c['nha']['id'],c['receiver']['id'])==(mode,assembly,target))
        r,=[r for r in trace['records'] if r['series']==s]
        data=(folder/r['current_dm']['ref']).read_bytes()
        text=[p.text for p in ET.fromstring(data).findall('./content/description/levelledPara[1]/para')][2:]
        record(s+' source bindings through request to actual XML',
            c==r['decision'] and c['sentences']==text and x.sha(data)==r['current_dm']['sha256']
            and all(lock[a['ref']]==a['sha256'] for a in r['bindings']))
    def mutate(name,path,value,code):
        a=deepcopy(src)
        z=a
        for part in path[:-1]:z=z[part]
        z[path[-1]]=value
        reject(name,lambda:lp.resolve(a,'CUSTOM','STACK-L'),'HOLD_'+code)
    t='stress_CUSTOM';p='plm_CUSTOM';cat='catalog_CUSTOM'
    for k in (t,p,cat):mutate('Missing '+k,[k],None,'SOURCE_SHAPE')
    mutate('No receiver',[t,'targets'],[],'SOURCE_SHAPE')
    mutate('Two first receivers',[t,'targets'],src[t]['targets']+src[p]['targets'],'SOURCE_SHAPE')
    mutate('Another MSN',[p,'scope','msns'],['003','004'],'SCOPE')
    mutate('Wrong cabin',[p,'scope','cabin'],'CAB-STD','SCOPE')
    mutate('Different station',[t,'scope','station'],'PACK-02','SCOPE')
    mutate('Stale baseline',[cat,'scope','baseline_revision'],'03','SCOPE')
    mutate('Stale stack',[t,'scope','stack_revision'],'03','SCOPE')
    mutate('Stale receiver revision',[t,'targets',0,'revision'],'02','UNRESOLVED_OCCURRENCE')
    mutate('Unresolved instance',[t,'targets',0,'occurrence'],'UNKNOWN','UNRESOLVED_OCCURRENCE')
    mutate('Wrong support instance',[t,'subject','occurrence'],'PACK-01-SUPPORT-A','DIFFERENT_SUPPORTS')
    mutate('Unaccepted structural record',[t,'status'],'DRAFT','SOURCE_SHAPE')
    mutate('Indirect mechanical path',[t,'direct'],False,'SOURCE_SHAPE')
    mutate('PLM cannot assert mechanical receiver',[t,'owner'],'PLM','STRESS')
    mutate('Reusing the hierarchy predicate',[t,'relation'],'PART_OF','STRESS')
    mutate('Duplicate occurrence under second identity',[cat,'nodes',2,'occurrence'],
        src[cat]['nodes'][1]['occurrence'],'DUPLICATE_OCCURRENCE')
    mutate('Receiver is the support itself',[t,'targets'],[src[t]['subject']],'SELF_REFERENCE')
    mutate('Unclear nomenclature',[cat,'nodes',2,'name'],'cooling pack installation assembly','AMBIGUOUS_TERM')
    for name in ['primary structure','secondary-structure','nha','next-higher assembly']:
        mutate('Forbidden receiver label '+name,[cat,'nodes',2,'name'],name,'UNSUPPORTED_TERM')
    # Counterfactuals change one relation in memory only. They are never issued to the CSDB.
    a=deepcopy(src);a[t]['targets']=a[p]['targets']
    record('Same CUSTOM scope can select NHA if target really changes',
        lp.resolve(a,'CUSTOM','STACK-L')['mode']=='NHA')
    a=deepcopy(src);a[cat]['nodes'][2]['id']=a[t]['targets'][0]['id']=a[p]['targets'][0]['id']
    record('Shared item ID and revision across distinct occurrences do not license NHA',
        lp.resolve(a,'CUSTOM','STACK-L')['mode']=='NAMED_RECEIVER')
    events=[json.loads(line) for line in (folder/'events.jsonl').read_text('utf-8').splitlines()]
    with closing(sqlite3.connect(':memory:')) as db:
        db.executescript((x.BASE/'projection.sql').read_text('utf-8-sig'))
        for e in events:
            if e['id']=='X21-014':
                def send(patch,code,name):
                    m=deepcopy(e);patch(m)
                    m.pop('sha256');m['sha256']=x.digest(m)
                    x.CHECK.validate(m)
                    reject(name,lambda:x.ingest(db,m,lock),'HOLD_'+code)
                send(lambda m:m['payload']['load_path'].update(mode='NHA',sentences=[
                    'The support transfers the cooling pack loads to the next higher assembly (NHA).']),
                    'SEMANTIC_MISMATCH','Rehashed false NHA in a schema-valid request')
                send(lambda m:m['sources'].pop(-2),'RELATION_REFERENCES','Request drops stress reference')
                send(lambda m:m.update(msns=['004']),'MSNS','Partial serial range in a new draft')
                send(lambda m:m['payload'].update(assessment='X21-002'),'DRAFT_PARENTS','Old failed assessment reused')
                record('Held requests did not enter the journal',db.execute(
                    "SELECT count(*) FROM event WHERE id='X21-014'").fetchone()[0]==0)
            x.ingest(db,e,lock)
        rows=db.execute('SELECT msn,wording,dm_sha256 FROM load_path_trace ORDER BY msn').fetchall()
        record('CLDB projection resolves all serials and DM digests',
            rows==[(sn,r['decision']['mode'],r['current_dm']['sha256']) for r in trace['records'] for sn in r['msns']])
    # Negative end-to-end case: a well-formed re-hashed fixture lacks sufficient evidence.
    with TemporaryDirectory() as td:
        import shutil,subprocess
        root=Path(td)
        for k in [*lock,'input_lock.json']:
            dest=root/k;dest.parent.mkdir(exist_ok=True,parents=True);shutil.copyfile(x.BASE/k,dest)
        def reset(name,data):
            dest=root/name;dest.write_bytes((x.canonical(data)+'\n').encode())
            return x.sha(dest.read_bytes())
        affected=['sources/stress_CUSTOM.json','sources/disposition_CUSTOM.json']
        neg=deepcopy(src[t]);neg['targets']=[]
        dg=reset(affected[0],neg)
        auth=deepcopy(src['disposition_CUSTOM']);auth['digest_set'][t]=dg
        dh=reset(affected[1],auth)
        reset('input_lock.json',{**lock,affected[0]:dg,affected[1]:dh})
        res=subprocess.run([sys.executable,'-B','exchange.py','build','blocked'],cwd=root,capture_output=True,text=True)
        record('Missing receiver halts the full build even with renewed hashes and leaves no partial output',
            res.returncode!=0 and 'HOLD_SOURCE_SHAPE' in res.stderr and not (root/'blocked').exists())
    return dict(result='PASS',rule=lp.RULE,tests_passed=len(results),tests=results)

if __name__=='__main__':
    print(json.dumps(run(sys.argv[1] if len(sys.argv)>1 else x.BASE/'output'),indent=2))

