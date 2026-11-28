"""Fast float64 coherent information (value + analytic gradient) for rank-r symmetric-subspace inputs
to D_p^{(x)n}.  Same block formula as the deposit's evaluator/coh_info.py, but the state-independent
kernel is built directly as positive-coefficient polynomials (no coherent-state basis solve, so no
conditioning loss), and stored sparsely using the magnetisation selection rule k - l = x - y.

B_f[(r,x),(s,y)] = sum_l K_f[x,y,l] psi_r[l + x - y] conj(psi_s[l])      (psi normalised)
I_c = sum_f mult_f [H(sum_r B_f[r,r]) - H(B_f)]
"""
from __future__ import annotations
import math
import numpy as np
import scipy.sparse as sp

LOG2 = math.log(2.0)


def _binom_row(m):
    return np.array([math.comb(m, i) for i in range(m + 1)], dtype=np.float64)


class Kernel:
    def __init__(self, n: int, p: float):
        self.n, self.p = n, float(p)
        m = n + 1
        al, be, ga = 1 - 2 * p, 2 * p, 1 - 4 * p
        # PA[a] = (al + be t)^a, PDd[j] = (be + al t)^j as coefficient arrays (length m)
        PA = np.zeros((m, m)); PD = np.zeros((m, m))
        for a in range(m):
            b = _binom_row(a)
            PA[a, :a + 1] = b * al ** (a - np.arange(a + 1)) * be ** np.arange(a + 1)
            PD[a, :a + 1] = b * be ** (a - np.arange(a + 1)) * al ** np.arange(a + 1)
        sq = np.sqrt(np.array([float(math.comb(n, k)) for k in range(m)]))
        detsc = be * al  # 2p(1-2p)
        self.blocks = []
        for f in range((n + 1) // 2, n + 1):
            d = 2 * f - n
            D = n - f
            mult = math.comb(n + 1, f + 1) * (d + 1) // (n + 1)
            R = np.zeros((d + 1, d + 1, m))
            for r in range(d + 1):
                n1 = d - r
                cr = _binom_row(r)
                gpow_j = ga ** (r - np.arange(r + 1))  # gamma^{r-j}
                for i in range(n1 + 1):
                    # PA[n1-i] * PD[j] for j=0..r, truncated to degree <= n1-i+j  (<= d)
                    deg = n1 - i + r
                    w = math.comb(n1, i) * ga ** i
                    for j in range(r + 1):
                        poly = np.convolve(PA[n1 - i, :n1 - i + 1], PD[j, :j + 1])
                        R[r, i + j, i:i + poly.size] += (w * cr[j] * gpow_j[j]) * poly
            # multiply by (1+t)^{2D} * detsc^D
            if D:
                bD = _binom_row(2 * D) * detsc ** D
                Rn = np.zeros_like(R)
                for e in range(2 * D + 1):
                    Rn[:, :, e:] += bD[e] * R[:, :, :m - e]
                R = Rn
            # dicke_power scale sqrt(C(d,r)/C(d,cc))
            cd = _binom_row(d)
            R *= np.sqrt(cd[:, None] / cd[None, :])[:, :, None]
            # 1/sqrt(C(n,k) C(n,l)) with k = l + x - y
            xs = np.arange(d + 1)
            M = xs[:, None] - xs[None, :]                     # x - y
            l = np.arange(m)
            k = l[None, None, :] + M[:, :, None]
            valid = (k >= 0) & (k <= n)
            kk = np.clip(k, 0, n)
            K = np.where(valid, R / (sq[kk] * sq[l][None, None, :]), 0.0)
            idx = M + n
            Sc = sp.csr_matrix((np.ones(idx.size), (idx.reshape(-1), np.arange(idx.size))), shape=(2 * n + 1, idx.size))
            self.blocks.append((f, d, mult, K, idx, Sc))
        self.m = m

    def _shifted(self, psi):
        """S[M+n, r, l] = psi_r[l + M] (zero outside)."""
        n, m = self.n, self.m
        rank = psi.shape[0]
        S = np.zeros((2 * n + 1, rank, m), dtype=np.complex128)
        for Mi in range(-n, n + 1):
            lo, hi = max(0, -Mi), min(m, m - Mi)
            S[Mi + n, :, lo:hi] = psi[:, lo + Mi:hi + Mi]
        return S

    def value(self, psi, grad=False, details=False):
        psi = np.asarray(psi, dtype=np.complex128)
        nrm = np.sqrt((np.abs(psi) ** 2).sum())
        psi = psi / nrm
        rank = psi.shape[0]
        S = self._shifted(psi)                                  # (2n+1, rank, m)
        V = np.einsum("Mrl,sl->Mrsl", S, psi.conj())            # (2n+1, r, s, m)
        total = 0.0
        tr = 0.0
        gW = np.zeros_like(V) if grad else None
        mineig = 1.0
        for f, d, mult, K, idx, Sc in self.blocks:
            Vg = V[idx]                                          # (d+1,d+1,r,s,m)
            Bt = np.einsum("xyl,xyrsl->rxsy", K, Vg).reshape(rank * (d + 1), rank * (d + 1))
            Bt = 0.5 * (Bt + Bt.conj().T)
            outb = sum(Bt[r * (d + 1):(r + 1) * (d + 1), r * (d + 1):(r + 1) * (d + 1)] for r in range(rank))
            ej, Uj = np.linalg.eigh(Bt)
            eo, Uo = np.linalg.eigh(outb)
            mineig = min(mineig, ej.min(), eo.min())
            ejc = np.clip(ej, 1e-300, None); eoc = np.clip(eo, 1e-300, None)
            Hj = -float(np.sum(np.where(ej > 0, ej * np.log2(ejc), 0)))
            Ho = -float(np.sum(np.where(eo > 0, eo * np.log2(eoc), 0)))
            total += mult * (Ho - Hj)
            tr += mult * float(np.trace(outb).real)
            if grad:
                Lj = (Uj * np.log2(ejc)) @ Uj.conj().T
                Lo = (Uo * np.log2(eoc)) @ Uo.conj().T
                G = mult * (Lj - np.kron(np.eye(rank), Lo))       # dI = Tr(G dB)
                Gr = G.reshape(rank, d + 1, rank, d + 1)           # G[s,y,r,x]
                E = Gr.transpose(3, 1, 2, 0)                       # E[x,y,r,s] = G[(s,y),(r,x)]
                contrib = np.einsum("xyrs,xyl->xyrsl", E, K).reshape((d + 1) ** 2, -1)
                gW += (Sc @ contrib).reshape(gW.shape)
        if not grad:
            return (total, {"trace": tr, "min_eig": mineig}) if details else total
        # dI/dconj(psi_s[l]) = sum_M sum_r gW[M,r,s,l] psi_r[l+M]
        gbar = np.einsum("Mrsl,Mrl->sl", gW, S)
        g = 2 * gbar                                            # real gradient as complex (d/dRe + i d/dIm)
        # chain rule through normalisation psi = x/|x|
        g = (g - np.real(np.vdot(psi, g)) * psi) / nrm
        return total, g
