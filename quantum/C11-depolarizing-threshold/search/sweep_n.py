"""Zero-input sweep driver: lift a seed state to n qubits, then alternate L-BFGS (analytic gradient,
fastci.Kernel) and float-threshold re-estimation until the time budget runs out.
usage: python sweep_n.py N SEED(.c128|.json) LIFTMODE TMAX_SECONDS [ITERS_PER_ROUND]"""
import sys, time, json, numpy as np
from c11lib import *
n=int(sys.argv[1]); seed=sys.argv[2]; mode=sys.argv[3]; tmax=float(sys.argv[4]); iters=int(sys.argv[5]) if len(sys.argv)>5 else 400
psi=load(seed)
if psi.shape[1]-1!=n: psi=lift(psi,n,mode)
t0=time.time(); stem=f"results/n{n}_best"
p=0.0649
if ic(psi,p)<=0: p=0.0645
pth=threshold(psi,p); best=(pth,psi)
print(f"n={n} seed={seed} mode={mode} start thr={pth:.8f}",flush=True)
rd=0
while time.time()-t0<tmax:
    pw=best[0]+2e-6
    psi2,v,nit=optimise(best[1],pw,maxiter=iters)
    p2=threshold(psi2,pw)
    print(f"  round {rd}: opt@{pw:.8f} I_c={v:+.3e} nit={nit} thr={p2:.8f} ({time.time()-t0:.0f}s)",flush=True)
    if p2>best[0]+1e-9:
        best=(p2,psi2); save(psi2,stem,{"p_float_threshold":p2,"seed":seed,"lift":mode})
    elif nit<iters: break
    rd+=1
print(f"FINAL n={n} thr={best[0]:.8f}",flush=True)
