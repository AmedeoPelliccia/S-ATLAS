"""Conditional retrieval experiment. No external connector and no write-back."""
import argparse,csv,hashlib,json,math
from pathlib import Path
from windows import BASE, LOCK, check, ceiling, better, eligible, read
import comfort,oracle
C_SHA='2bd2f1bea51607406cd0f9c3547caab1feaae7f918df6fc121434d378fc18dcc'
SCOPE='G1-A / fixed objectives / uniform static scaling / X21 floor damping only'
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def compile_index():
    for path,sha in [(BASE/'inputs'/k,v) for k,v in LOCK.items()]+[(BASE/'comfort.py',C_SHA)]:
        check(digest(path)==sha,'HOLD: source revision '+path.name)
    with (BASE/'inputs'/'assessments.csv').open(encoding='utf-8-sig',newline='') as f:
        rows=[r for r in csv.DictReader(f) if r['scenario']=='A']
    check(len(rows)==1024 and {int(r['candidate_id']) for r in rows}==set(range(1024)),'HOLD: population')
    A={int(r['candidate_id']):r for r in rows if eligible(r,1.)}
    score={i:(float(r['mass_g']),float(r['cost_index'])) for i,r in A.items()}
    for s in comfort.STACKS.values():
        check(score[s['layout_id']][0]==s['bracket_mass_g'],'HOLD: X21 binding')
    cuts={}
    for i in A:
        parents=[j for j in A if better(score[j],score[i])]
        lo=max((ceiling(A[j]) for j in parents),default=0.)
        cuts[i]=(lo,ceiling(A[i]),[j for j in parents if ceiling(A[j])==lo])
    return A,cuts

def thresholds(s):
    """Minimum nonnegative damping per tone, conditional on this locked model."""
    cfg=comfort.INTERFACES['STD']
    other=comfort.INTERFACES['ISO']
    for k in ('floor_modal_mass_kg','floor_k_N_m'):
        check(cfg[k]==other[k],'HOLD: damping is not the only interface change')
    model=comfort.MODEL
    req=comfort.REQUIREMENT
    m=model['pack_mass_kg']+s['bracket_mass_g']/1000
    M=cfg['floor_modal_mass_kg']
    out={}
    for f in model['frequencies_hz']:
        w=math.tau*f
        q=complex(s['support_k_N_m'],w*s['support_c_Ns_m'])
        a=q-m*w*w
        d0=a*(q+cfg['floor_k_N_m']-M*w*w)-q*q
        d1=1j*w*a
        target=w*w*abs(q)*model['force_rms_N']*(1+req['amplitude_allowance_fraction'])/req['limit_m_s2']
        # |d0 + c*d1|^2 - target^2 = u*c^2 + v*c + z
        u,v,z=abs(d1)**2,2*(d0.conjugate()*d1).real,abs(d0)**2-target**2
        check(u>0 and v>=0,'HOLD: no monotonicity proof')
        out[f]=0 if z>=0 else -2*z/(v+math.sqrt(v*v-4*u*z))
    return out

def assess_at(s,c):
    it=dict(comfort.INTERFACES['STD'],floor_c_Ns_m=c,id='LAB-FLOOR-'+str(c))
    return comfort.assess(s,it)
def query(index,previous,factor,c,scope=SCOPE,previous_c=None):
    previous_c=c if previous_c is None else previous_c
    check(scope==SCOPE,'HOLD: context changed')
    check(all(type(x) in (float,int) and math.isfinite(x) for x in (previous,factor,c,previous_c)),'HOLD: invalid number')
    check(1<=previous<=1.15 and 1<=factor<=1.15 and 2200<=c<=11000 and 2200<=previous_c<=11000,'HOLD: outside domain')
    A,cuts=index
    check(all(abs(x-hi)>1e-8 for _,hi,_ in cuts.values() for x in (previous,factor)),
          'HOLD: near a static boundary')
    def at(x):
        return {i for i,(lo,hi,_) in cuts.items() if lo<x<=hi}
    old,new=at(previous),at(factor)
    entries=[]
    for i in sorted(new-old):
        lo,hi,ids=cuts[i]
        entries.append(dict(id=i,assessment_sha256=A[i]['digest'],last_dominators=ids,
           lower_exclusive=lo,feasibility_ceiling=hi,
           reason='last dominator lost' if factor>previous else 'feasibility regained'))
    stacks=[]
    for name,s in comfort.STACKS.items():
        i=s['layout_id']
        t=thresholds(s)
        cut=max(t.values())
        check(min(abs(c-cut),abs(previous_c-cut))>1e-5,'HOLD: near vibration boundary')
        result=assess_at(s,c)
        ok=result['verdict']=='PASS'
        check(ok==(c>=cut),'HOLD: disagreement with vibration solver')
        was=eligible(A[i],previous) and previous_c>=cut
        now=eligible(A[i],factor) and ok
        stacks.append(dict(previous_both=was,transition=("REVIEW" if now else "WITHDRAW") if was!=now else "UNCHANGED",stack=name,layout=i,tip_mm=factor*float(A[i]['tip_mm']),
            static_ok=eligible(A[i],factor),comfort_ok=ok,comfort_peak_m_s2=result['worst_upper_m_s2'],
            context_sha256=result['context_sha256'],both_screens=ok and eligible(A[i],factor)))
    return dict(status='PROPOSED' if old!=new or any(r['transition']!='UNCHANGED' for r in stacks) else 'OBSERVED',previous_floor_c_Ns_m=previous_c,scope=scope,inputs=LOCK,
            vibration_model_sha256=C_SHA,previous_factor=previous,factor=factor,floor_c_Ns_m=c,
            static_pareto=sorted(new),entered=entries,exited=sorted(old-new),independent_stack_checks=stacks,
            eligible_action='review_only',ratification=False,write_back=False,dm_request=False)

def audit(idx):
    proof={}
    for label,s in comfort.STACKS.items():
        cuts=thresholds(s)
        cut=max(cuts.values())
        cset={2200+10*k for k in range(881)}
        if 2200<cut<11000:
            cset.update([cut-.001,cut+.001])
        for c in sorted(cset):
            r=assess_at(s,c)
            check(all((p['verdict']=='PASS')==(c>=cuts[p['frequency_hz']]) for p in r['points']),'tone discrepancy')
        proof[label]=dict(c_threshold_Ns_m=cut,controlling_hz=[f for f,x in cuts.items() if x==cut] if cut else [],
            evaluated_points=len(cset)*len(cuts),per_tone_thresholds=cuts)
    # Try a lossy shortcut. The baseline and final peak frequencies are known retrospectively.
    s=comfort.STACKS["L"]
    endpoints=[assess_at(s,c)["governing_hz"] for c in [2200,11000]]
    wrong=[]
    for c in range(2200,11001,10):
        v=assess_at(s,c)
        if all(p["verdict"]=="PASS" for p in v["points"] if p["frequency_hz"] in endpoints) and v["verdict"]=="FAIL":
            wrong.append(c)
    sample=assess_at(s,6200)
    check(wrong==list(range(6140,6400,10)) and sample['failed_points']==4,'shortcut audit')
    shortcut=dict(retained_hz=endpoints,grid_count=881,step_Ns_m=10,wrong_acceptances=wrong,
                  at_6200=sample,assumption='two endpoint tones instead of the full 31')
    cases=[query(idx,1,1,2200),query(idx,1,1,11000,previous_c=2200),query(idx,1,1.003,11000),query(idx,1.146,1.147,11000)]
    check(cases[1]["independent_stack_checks"][0]["transition"]=="REVIEW" and cases[2]["independent_stack_checks"][0]["transition"]=="WITHDRAW","composite decision")
    check([[r['both_screens'] for r in x['independent_stack_checks']] for x in cases]==
          [[False,True],[True,True],[False,True],[False,False]],'unexpected stack selection')
    check([k['id'] for k in cases[-1]['entered']]==[921] and cases[-1]['exited']==[933],'swap')
    check([k['id'] for k in query(idx,1.147,1.146,2200)['entered']]==[933],'reverse')
    direct=oracle.compute(read(BASE/'inputs'/'model.json'),1.003)
    for r in cases[2]['independent_stack_checks']:
        check(abs(r['tip_mm']-direct[r['layout']]['tip'])<1e-10,'extra static check')
    checks=[]
    for args in [(1,.99,2200),(1,1,11001),(1,1,2200,'different'),(1,math.nan,2200),
                 (1,idx[1][933][1],2200),(1,1,max(thresholds(comfort.STACKS['L']).values()))]:
        try:query(idx,*args)
        except ValueError as ex:checks.append(str(ex))
        else:raise ValueError('missing HOLD')
    return dict(lossy_shortcut=shortcut,analytic_damping_check=proof,cases=cases,negative_controls=checks,reverse_ok=True)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--previous',type=float,default=1.146)
    p.add_argument('--factor',type=float,default=1.147)
    p.add_argument('--damping',type=float,default=11000.)
    p.add_argument('--previous-damping',type=float)
    p.add_argument('--audit',action='store_true')
    a=p.parse_args()
    try:
        index=compile_index()
        output=audit(index) if a.audit else query(index,a.previous,a.factor,a.damping,previous_c=a.previous_damping)
    except (OSError,ValueError,ArithmeticError,KeyError) as err:
        print(json.dumps(dict(status='HOLD',error=str(err),write_back=False,dm_request=False)))
        raise SystemExit(2)
    print(json.dumps(output,indent=2,allow_nan=False))
