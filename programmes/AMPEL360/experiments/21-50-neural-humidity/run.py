"""Educational S-ATLAS 21-50 ablation. All measurements and coefficients are artificial."""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS", "BLIS_NUM_THREADS"):
    os.environ[key] = "1"

import hashlib
import json
import platform
import sys
import warnings
from pathlib import Path
import numpy as np
import scipy
import sklearn
from sklearn.exceptions import ConvergenceWarning
from sklearn.linear_model import LinearRegression
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler
from threadpoolctl import threadpool_limits

HERE = Path(__file__).resolve().parent
N, TRAIN, STEPS, DT_H = 80, 60, 24, 1/12
SEEDS = range(20)
FEATURES = ["dry_air_kg_s", "inlet_degC", "humidity_g_per_kg_dry_air"]
FIELDS = FEATURES + ["synthetic_input_kW"]

def digest(arrays):
    h = hashlib.sha256()
    for a in arrays:
        b = np.ascontiguousarray(a, dtype="<f8")
        h.update(str(b.shape).encode("ascii"))
        h.update(b.tobytes())
    return h.hexdigest()

def demand(flow, temp, w):
    # Synthetic sensible and moisture-dependent terms in kW. No real aircraft data.
    return flow * ((temp - 12) + 2.5 * np.maximum(w - 8, 0))

def sample():
    rng = np.random.default_rng(2150)
    def variable(low, high, jitter):
        return np.clip(rng.uniform(low, high, (N,1)) + rng.normal(0,jitter,(N,STEPS)),low,high)
    flow = variable(0.6, 1.4, 0.12)
    temp = variable(24, 34, 1.2)
    w = variable(6, 16, 0.8)
    cop = 2.8 - 0.035*(temp-29) + rng.normal(0,0.07,(N,1))
    power = 1.5 + demand(flow, temp, w)/cop + rng.normal(0,0.16,(N,STEPS))
    return np.stack((flow,temp,w,power),axis=-1)

def metrics(y, pred):
    error = (pred-y).reshape(-1,STEPS)
    return dict(power_mae_kW=float(np.abs(error).mean()),
                profile_energy_mae_kWh=float(np.abs(error.sum(axis=1)*DT_H).mean()))

def fit(seed, x, z, y, scale):
    net = MLPRegressor(hidden_layer_sizes=(12,), activation="tanh", solver="lbfgs",
        alpha=0.1, max_iter=3000, max_fun=15000, tol=1e-3, random_state=seed)
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always", ConvergenceWarning)
        net.fit(x,y)
    pred = scale.inverse_transform(net.predict(z)[:,None]).ravel()
    params = net.coefs_+net.intercepts_
    return pred, dict(weights=digest(params), predictions=digest([pred]),
        iterations=int(net.n_iter_),warnings=[str(r.message) for r in caught])

def main():
    data = sample()
    train = data[:TRAIN].reshape(-1,4)
    test = data[TRAIN:].reshape(-1,4)
    a, b = train[:, :3], test[:, :3]
    target, actual = train[:,3], test[:,3]
    yscale = StandardScaler().fit(target[:,None])
    y = yscale.transform(target[:,None]).ravel()
    summary = dict(python=sys.version.split()[0],platform=platform.platform(),
        numpy=np.__version__,sklearn=sklearn.__version__,scipy=scipy.__version__,
        generator_seed=2150, profiles=N,train_profiles=TRAIN,steps=STEPS,step_h=DT_H,
        fields=FIELDS,data_sha256=digest([data]),test_count=len(test),
        cases={})
    # Controls preserve every test row. Only the humidity column changes.
    for case in ("missing","mislinked","aligned"):
        x,z=a.copy(),b.copy()
        if case=="missing":
            x[:,2]=z[:,2]=a[:,2].mean()
        elif case=="mislinked":
            # Pair each record with another profile at the same time step, within split.
            for block in (x,z):
                block[:,2]=np.roll(block[:,2],STEPS)
        xscale=StandardScaler().fit(x)
        xs,zs=xscale.transform(x),xscale.transform(z)
        base=1.5+demand(*z.T)/2.8
        linear=LinearRegression().fit(x,target).predict(z)
        rows=[]
        predictions=[]
        for seed in SEEDS:
            pred,meta=fit(seed,xs,zs,y,yscale)
            if not np.isfinite(pred).all():
                raise RuntimeError("Non-finite prediction")
            rows.append(dict(seed=seed,**meta,**metrics(actual,pred)))
            predictions.append(pred)
        replay,check=fit(0,xs,zs,y,yscale)
        repeat=all(rows[0][key]==check[key] for key in ("weights","predictions"))
        stats={}
        for name in ("power_mae_kW","profile_energy_mae_kWh"):
            v=np.array([r[name] for r in rows])
            stats[name]=dict(mean=float(v.mean()),sd=float(v.std(ddof=1)),
                             minimum=float(v.min()),maximum=float(v.max()))
        spread=float(np.std(predictions,axis=0,ddof=1).mean())
        summary["cases"][case]=dict(mlp=stats,
            test_coverage=len(z)/len(b),mean_pointwise_seed_sd_kW=spread,
            seed_0_replay_equal=repeat,repeat_check=check,linear=metrics(actual,linear),
            fixed_formula=metrics(actual,base),seeds=rows)
        print(case, stats, "pointwise SD",spread,"replay",repeat,"warnings",
            sum(bool(r['warnings']) for r in rows),"linear",metrics(actual,linear),
            "fixed",metrics(actual,base),flush=True)
    (HERE/"results.json").write_text(json.dumps(summary,indent=2,allow_nan=False)+"\n",encoding="utf-8")

if __name__=="__main__":
    with threadpool_limits(limits=1):
        main()

