import json, math, time, numpy as np
from scipy.optimize import minimize
from fastci import Kernel

_KC = {}
def kernel(n, p):
    key = (n, round(p, 12))
    if key not in _KC:
        if len(_KC) > 2: _KC.pop(next(iter(_KC)))
        _KC[key] = Kernel(n, p)
    return _KC[key]

def to_x(psi): return np.concatenate([psi.real.ravel(), psi.imag.ravel()])
def to_psi(x, n):
    h = x.size // 2
    return (x[:h] + 1j * x[h:]).reshape(2, n + 1)

def normalise(psi): return psi / np.linalg.norm(psi)

def optimise(psi0, p, maxiter=500, scale=1e4, log=None):
    n = psi0.shape[1] - 1
    K = kernel(n, p)
    def fg(x):
        psi = to_psi(x, n)
        v, g = K.value(psi, grad=True)
        return -v * scale, -scale * to_x(g)
    x0 = to_x(normalise(psi0))
    res = minimize(fg, x0, jac=True, method="L-BFGS-B",
                   options=dict(maxiter=maxiter, maxcor=30, ftol=1e-16, gtol=1e-13, maxfun=int(maxiter * 1.5)))
    psi = normalise(to_psi(res.x, n))
    return psi, -res.fun / scale, res.nit

def ic(psi, p):
    return kernel(psi.shape[1] - 1, p).value(psi)

def threshold(psi, p0, tol=2e-9, margin=0.0):
    """Largest p with I_c(p) > margin, by secant + bracketing from p0 (I_c is ~linear in p near the root)."""
    f = lambda p: ic(psi, p) - margin
    a, fa = p0, f(p0)
    b = p0 + (1e-5 if fa > 0 else -1e-5)
    fb = f(b)
    for _ in range(40):
        if fb == fa: break
        c = b - fb * (b - a) / (fb - fa)
        c = min(max(c, p0 - 5e-3), p0 + 5e-3)
        a, fa, b, fb = b, fb, c, f(c)
        if abs(b - a) < tol: break
    # make sure returned p is on the positive side
    pr = b
    while f(pr) <= 0: pr -= tol
    return pr

def save(psi, path_stem, meta):
    psi.astype("<c16").tofile(path_stem + ".c128")
    d = {"n": psi.shape[1] - 1, "rank": 2, **meta, "psi_re": psi.real.tolist(), "psi_im": psi.imag.tolist()}
    json.dump(d, open(path_stem + ".json", "w"))

def load(path):
    if path.endswith(".c128"):
        return np.fromfile(path, dtype="<c16").reshape(2, -1)
    d = json.load(open(path)); return np.array(d["psi_re"]) + 1j * np.array(d["psi_im"])

def lift(psi, n_new, mode):
    n = psi.shape[1] - 1; m2 = n_new + 1; D = n_new - n
    out = np.zeros((2, m2), complex)
    if mode == "pad_low":          # keep the high-k (k ~ n) tail aligned
        out[:, D:] = psi
    elif mode == "pad_high":       # keep the low-k structure aligned
        out[:, :n + 1] = psi
    elif mode == "pad_mid":
        s = D // 2; out[:, s:s + n + 1] = psi
    elif mode == "resample":       # stretch on the k/n grid
        xo = np.arange(n + 1) / n; xn = np.arange(m2) / n_new
        for r in range(2):
            out[r] = np.interp(xn, xo, psi[r].real) + 1j * np.interp(xn, xo, psi[r].imag)
    else:
        raise ValueError(mode)
    return normalise(out)

def climb(psi, p_start, rounds=8, iters=400, log=print, tmax=1e9):
    """Alternate L-BFGS at fixed p and threshold re-estimation, raising p each round."""
    t0 = time.time()
    pth = threshold(psi, p_start)
    best = (pth, psi)
    for rd in range(rounds):
        pw = best[0] + 2e-6
        psi2, v, nit = optimise(best[1], pw, maxiter=iters)
        p2 = threshold(psi2, pw)
        log(f"  round {rd}: opt@p={pw:.8f} I_c={v:+.3e} nit={nit} -> thr={p2:.8f} ({time.time()-t0:.0f}s)")
        if p2 > best[0] + 2e-9:
            best = (p2, psi2)
        else:
            if nit < iters: break
        if time.time() - t0 > tmax: break
    return best
