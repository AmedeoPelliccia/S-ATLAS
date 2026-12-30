"""Planar Euler-Bernoulli frame, synthetic illustration, N-mm units."""
import numpy as np
from itertools import product
import json, hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def read(n):
    return json.loads((ROOT/n).read_text(encoding="utf-8-sig"))
def fingerprint(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
M=1024
IDS=np.arange(M)
X=((IDS[:,None]>>np.arange(10))&1).astype(float)
def bits(i): # rib R01 on left, R10 on right
    return format(int(i),'010b')[::-1]
def geometry(g):
    xy=np.array([(x,y) for x,h in zip(g['stations_mm'],g['heights_mm']) for y in (0,h)],dtype=float)
    fixed=[(j,j+2,*g['rail_mm']) for j in range(10)]+[(j,j+1,*g['post_mm']) for j in range(0,12,2)]
    ribs=[(j,j+3 if j%2==0 else j+1,g['rib_b_mm'],h) for j,h in enumerate(g['rib_h_mm'])]
    return xy,fixed,ribs
def frame_element(a,b,B,H,E,xy):
    dx,dy=xy[b]-xy[a]
    L=float(np.hypot(dx,dy))
    c,s=dx/L,dy/L
    T=np.kron(np.eye(2),np.array([[c,s,0],[-s,c,0],[0,0,1.]]))
    A=B*H
    I=B*H**3/12
    t=E*A/L
    w=E*I/L**3
    k=np.array([[t,0,0,-t,0,0],[0,12*w,6*L*w,0,-12*w,6*L*w],
       [0,6*L*w,4*L*L*w,0,-6*L*w,2*L*L*w],[-t,0,0,t,0,0],
       [0,-12*w,-6*L*w,0,12*w,-6*L*w],[0,6*L*w,2*L*L*w,0,-6*L*w,4*L*L*w]])
    ix=np.r_[3*a:3*a+3,3*b:3*b+3]
    K=np.zeros((36,36))
    K[np.ix_(ix,ix)]=T.T@k@T
    return K,ix,k@T,A,I,H,L
def model(g,idx=IDS):
    idx=np.asarray(idx).reshape(-1)
    xy,fixed,ribs=geometry(g)
    elems=[frame_element(*e,g['E_MPa'],xy) for e in fixed+ribs]
    flags=np.column_stack([np.ones((len(idx),len(fixed))),X[idx]])
    K=np.einsum('ne,eij->nij',flags,np.array([e[0][6:,6:] for e in elems]),optimize=True)
    F=np.zeros((30,len(g['loads_N'])))
    F[-3:-1]=np.asarray(g['loads_N']).T
    q=np.linalg.solve(K,np.broadcast_to(F,(len(K),*F.shape)))
    residual=np.abs(K@q-F).max(axis=(1,2))
    if residual.max()>1e-5:raise ValueError('equilibrium')
    tip=np.linalg.norm(q[:,-3:-1,:],axis=1)
    disp=np.pad(q,((0,0),(6,0),(0,0)))
    stresses=[]
    for j,(_,ix,local,A,I,H,L) in enumerate(elems):
        loads=local@disp[:,ix,:]
        sig=np.abs(loads[:,[0,3]])/A+np.abs(loads[:,[2,5]])*H/(2*I)
        stresses.append(sig.max(axis=1)*flags[:,j,None])
    stress=np.stack(stresses,axis=1).max(axis=1)
    mass_e=np.array([A*L*g['rho_g_mm3'] for _,_,_,A,_,_,L in elems])
    mass=flags@mass_e+g['fittings_g']
    z=X[idx]
    # Synthetic build index. No currency or energetic conversion.
    cost=g['base_cost']+z@(np.asarray(g['cleanup'])+mass_e[-10:]*g['per_g'])+g['pair_cleanup']*(z[:,::2]*z[:,1::2]).sum(axis=1)
    cost+=g["joint_cleanup"]*(z[:,:-2:2]*z[:,3::2]+z[:,1:-1:2]*z[:,2::2]).sum(axis=1)
    access=sum(z[:,a-1]*z[:,b-1] for a,b in g['incompatible_pairs'])
    return dict(mass=mass,cost=cost,access=access,tip=tip.max(axis=1),stress=stress.max(axis=1),
                residual=residual,**{'u'+str(i+1):u for i,u in enumerate(tip.T)},
                **{'s'+str(i+1):s for i,s in enumerate(stress.T)})
def limits(d,rule):
    return np.column_stack([d['tip']>rule['tip_mm'],d['stress']>rule['stress_MPa'],d['access']>0])
def allowed(d,rule):
    return ~limits(d,rule).any(axis=1)

