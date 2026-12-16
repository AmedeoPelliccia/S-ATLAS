"""Conditional Pareto membership for the locked S-ATLAS G1 family. Synthetic research only."""
from pathlib import Path
import collections,csv,hashlib,io,json,sys,subprocess
import oracle
BASE=Path(__file__).resolve().parent
LOCK={'model.json':'0305cb28b8680f0c47dad3cbe4aa70015cb943a3365ddeb7e1868a838016f042',
      'assessments.csv':'d956915c359f29ee269ddb89dfd4d748a9ff7efb44cd7fc622e0c26834a17d1d',
      'plan.json':'635f3e58d91b98f1c17c3d578ab81d09404f7540c5d6310415eee9818bd5a39b'}
def check(cond,why):
    if not cond: raise ValueError(why)
def write(path,o):path.write_bytes((json.dumps(o,indent=2,ensure_ascii=True,allow_nan=False)+'\n').encode())
def write_csv(path,rows):
    f=io.StringIO(newline='')
    wr=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
    wr.writeheader();wr.writerows(rows);path.write_bytes(f.getvalue().encode('utf-8'))
def read(p):return json.loads(p.read_text('utf-8-sig'))
def ceiling(r):
    return min(.55/float(r['tip_mm']),140/float(r['stress_mpa']))
def better(a,b):
    return a[0]<=b[0] and a[1]<=b[1] and a!=b
def eligible(row,factor):
    return int(row['obstructed'])==0 and ceiling(row)>=factor
def build(out):
    inputs=BASE/'inputs'
    check(not out.exists(),'Choose a new output directory')
    for f,h in LOCK.items():
        check(hashlib.sha256((inputs/f).read_bytes()).hexdigest()==h,'HOLD: input drift '+f)
    out.mkdir()
    plan=read(inputs/'plan.json')['scenarios']
    model=read(inputs/'model.json')
    # Only scenario A is read for prediction. Prior statuses and future outcomes are not predictors.
    with (inputs/'assessments.csv').open(encoding='utf-8-sig',newline='') as f:
        A={int(r['candidate_id']):r for r in csv.DictReader(f) if r['scenario']=='A'}
    check(set(A)==set(range(1024)),'incomplete baseline')
    score={i:(float(r['mass_g']),float(r['cost_index'])) for i,r in A.items()}
    active=[i for i in sorted(A) if eligible(A[i],1.)]
    D={i:[j for j in active if better(score[j],score[i])] for i in active}
    last={i:ceiling(A[i]) for i in active}
    # The upper endpoint is closed. A dominator remains present at its own upper endpoint.
    cuts={i:max([last[j] for j in D[i]],default=0.) for i in active}
    def at(f):
        check(1<=f<=1.15,'HOLD: outside study')
        return {i for i in active if cuts[i]<f<=last[i]}
    ids={i for i in active if not D[i] or cuts[i]<min(last[i],1.15)}
    old=at(1);final=at(1.15)
    hidden=ids-old-final
    windows=[]
    for i in sorted(active,key=lambda i:(cuts[i],i)):
        critical=[j for j in D[i] if last[j]==cuts[i]]
        windows.append(dict(id=i,pareto_somewhere=int(i in ids),
            category=('A' if i in old else 'C' if i in final else 'INTERIOR' if i in hidden else 'NO_WINDOW'),
            lower_bound=max(1,cuts[i]),lower_closed=int(not D[i]),upper_bound=min(last[i],1.15),
            upper_closed=1,feasibility_ceiling=last[i],dominators_A=len(D[i]),
            last_blockers=' '.join(map(str,critical)),mass_g=score[i][0],cost_index=score[i][1],
            cause='tip' if .55/float(A[i]['tip_mm'])<=140/float(A[i]['stress_mpa']) else 'stress',
            parent_digest=A[i]['digest']))
    write_csv(out/'windows.csv',windows)
    write(out/'dominance_A.json',{str(i):D[i] for i in active})
    # Exact feasibility-set partition. We verify the open/closed direction of the inequalities
    # at boundaries algebraically. Floating-point comparisons with fresh solves avoid exact cuts.
    breaks=sorted({last[i] for i in active if 1<last[i]<1.15})
    knots=[1.0]+breaks+[1.15]
    midpoints={(lo+hi)/2 for lo,hi in zip(knots,knots[1:])}
    grid={i/1000 for i in range(1000,1151)}
    def exhaustive(f):
        pool=[i for i in A if eligible(A[i],f)]
        return {i for i in pool if not any(better(score[j],score[i]) for j in pool)}
    for f in knots:
        check(at(f)==exhaustive(f),'boundary direction')
    numeric=[];seen=set();max_tip=0;max_stress=0
    check(min(abs(f-v) for f in grid|midpoints for v in breaks)>1e-10,'near-boundary probe')
    for f in sorted(grid|midpoints):
        independent=oracle.compute(model,f)
        verdict=oracle.classify(independent,dict(plan['A'],load_factor=f))
        exact={i for i,v in verdict.items() if v[0]=='pareto'}
        physical={i for i,v in verdict.items() if v[0]!='reject'}
        check(exact==at(f) and physical=={i for i in active if f<=last[i]},'front/feasibility mismatch')
        check(all(abs(independent[i]['mass']-score[i][0])<1e-8 and
                  abs(independent[i]['cost']-score[i][1])<1e-8 for i in A),'objective drift')
        max_tip=max(max_tip,max(abs(independent[i]['tip']-f*float(A[i]['tip_mm'])) for i in A))
        max_stress=max(max_stress,max(abs(independent[i]['stress']-f*float(A[i]['stress_mpa'])) for i in A))
        seen.update(exact)
        numeric.append(dict(factor=f,grid=int(f in grid),midpoint=int(f in midpoints),feasible=len(physical),
            pareto=len(exact),ids=' '.join(map(str,sorted(exact))),mismatches=0))
    check(seen==ids,'missing window')
    check(max_tip<1e-8 and max_stress<1e-6,'linear scaling mismatch')
    write_csv(out/'sweep.csv',numeric)
    ranking=json.loads(subprocess.check_output([sys.executable,'-B',str(BASE/'compare.py'),str(inputs/'assessments.csv')]))
    check(ranking['populations']['C']['pareto']==sorted(final),'C validation')
    write(out/'retrieval.json',ranking)
    def hits(d):return len(set.union(*(at(i/1000) for i in range(1000,1151,d))))
    ans=dict(study='AGES-21-50-G1 / conditional Pareto membership',inputs=LOCK,write_back=False,
        strict_subsets_only=True,assumed_invariants=['fixed candidate set, objectives and constraints',
        'linear static frame, all loads scaled by the same positive factor', '1.000 <= factor <= 1.150'],
        counts=dict(layouts=len(A),feasible_A=len(active),D_pairs=sum(map(len,D.values())),
            pareto_A=len(old),pareto_C=len(final),union=len(ids),interior_only=len(hidden),
            no_window_feasible_A=len(active)-len(ids)),
        interior_only=sorted(hidden),initial=sorted(old),final=sorted(final),
        coverage=dict(endpoints_only=len(old|final),step_050=hits(50),step_010=hits(10),step_001=hits(1)),
        verification=dict(boundaries_checked_on_derived_limits=len(knots),changes_in_feasible_set=len(breaks),
            midpoints=len(midpoints),regular_grid=len(grid),unique_multipliers=len(numeric),
            fresh_layout_responses=len(A)*len(numeric),mismatches=0,
            max_tip_delta_mm=max_tip,max_stress_delta_MPa=max_stress),
        notes='Prospective index derived from A. Rechecked by full solves before comparison to B/C. No product action.')
    write(out/'summary.json',ans)
    return ans
if __name__=='__main__':
    print(json.dumps(build(Path(sys.argv[1]) if len(sys.argv)>1 else BASE/'trial'),indent=2))

