# Verification document: an improved certified lower bound on Open Quantum Problem C11

**Status of the claim.** The exact quantum-capacity threshold of the qubit depolarizing channel is **not** determined here, and Open Quantum Problem C11 is **not** solved. What is claimed is a candidate-specific, exact-arithmetic certificate that the one-shot coherent information of one explicit finite-n input is strictly positive at a higher noise rate than the previously published certified record.

**Intended use.** This document is written so that a reviewer with no other context, human or AI (including GPT-5.2 Astra), can audit every step, check the numbers against the cited sources, and look for mistakes, gaps, or overclaims. Numbers below are taken from files, terminal output, or public sources as indicated. Where a fact could not be independently reconfirmed from files on disk, that is stated explicitly.

**Author of the work being audited.** Sudhish Bommaraju.

**Date of this write-up.** 27 November 2026. **Updated 4 December 2026** to record the completed n = 80 certificate, which is now the best certified lower bound in this folder.

**Public problem statement.** [Open Quantum Problems, entry C11](https://openquantumproblems.com/p/C11).

---

## Contents

1. Problem statement
2. Our results
3. The state ansatz and computational reduction
4. Exactly how the work was done
5. Contents of the certificates (n = 52 and n = 80)
6. Threats to validity, and what a reviewer should check
7. Ready-to-paste reviewer prompt
8. Appendix (source of the search scripts, float sweep table, file hashes)

---

## 1. Problem statement

### 1.1 The question (C11)

The Open Quantum Problems catalogue entry C11 asks for the unassisted, memoryless quantum capacity of the qubit depolarizing channel, or at least for the positivity threshold

\[
q_* \;=\; \sup\{\, q\in[0,3/4] : Q(\mathcal{D}_q) > 0 \,\}.
\]

The catalogue's channel convention (total non-identity Pauli probability \(q\)) is

\[
\mathcal{D}_q(\rho) \;=\; (1-q)\,\rho + \frac{q}{3}\bigl(X\rho X + Y\rho Y + Z\rho Z\bigr).
\]

The complementary per-Pauli convention, used by the Krohn-Grimberghe certifier, the C11-EVO1 deposit, and this work, writes \(p = q/3\) and

\[
D_p(\rho) \;=\; (1-3p)\,\rho + p\bigl(X\rho X + Y\rho Y + Z\rho Z\bigr).
\]

These are the same family: each non-identity Pauli occurs with probability \(p\), and the total probability of a non-identity Pauli is \(q = 3p\). Equivalently, \(D_p(\rho) = (1-4p)\rho + 2p\,I\) when \(\operatorname{Tr}\rho = 1\), for \(p\in[0,1/3]\). **Every numerical threshold in this document is labelled with its convention.** Mixing \(p\) and \(q\), or mixing this convention with papers that use \(p\) for the total flip probability, is a common source of error.

### 1.2 Quantum capacity and the LSD theorem

The unassisted quantum capacity \(Q(\mathcal{N})\) of a channel \(\mathcal{N}\) is the highest rate at which quantum information can be transmitted with vanishing error in the memoryless (i.i.d.) setting. By the Lloyd-Shor-Devetak (LSD) theorem, it equals the regularized coherent information:

\[
Q(\mathcal{N}) \;=\; \lim_{n\to\infty} \frac{1}{n} \max_{\rho} I_c\bigl(\rho,\, \mathcal{N}^{\otimes n}\bigr).
\]

Standard references are Lloyd, Phys. Rev. A 55, 1613 (1997); Shor, *The quantum channel capacity and coherent information*, MSRI lecture (2002); Devetak, IEEE Trans. Inf. Theory 51, 44 (2005).

### 1.3 Coherent information

Entropies in this document are von Neumann entropies in bits (logarithm base 2). For an input state \(\rho\) of the channel \(\mathcal{N}\), with a purification \(|\psi_\rho\rangle\),

\[
I_c(\rho,\mathcal{N}) \;=\; S\bigl(\mathcal{N}(\rho)\bigr) - S\bigl((\mathrm{id}\otimes\mathcal{N})(|\psi_\rho\rangle\langle\psi_\rho|)\bigr).
\]

A strictly positive value of \(I_c(\rho, \mathcal{N}^{\otimes n})\) for any one \(n\) and any one explicit \(\rho\) is a lower bound on the one-shot coherent information, hence

\[
Q(\mathcal{N}) \;\ge\; \frac{1}{n}\, I_c\bigl(\rho,\, \mathcal{N}^{\otimes n}\bigr) \;>\; 0.
\]

This is a **lower bound on capacity at that noise rate**, not a determination of the capacity and not a determination of the threshold \(q_*\). Single-use (or few-copy) optimization is not in general equal to the capacity, which is why C11 remains open even after many explicit positive-\(I_c\) constructions.

### 1.4 Extending positivity to all smaller noise rates

The C11-EVO1 deposit README states the extension as follows (quoted in substance, not as a proof): by the LSD theorem **and the monotonicity of coherent information in \(p\) for a fixed input (the depolarizing family is divisible)**, a certified-positive evaluation at one \(p\) proves \(Q(D_{p'})>0\) for all \(p'\le p\).

The divisibility argument a reviewer should check is this.

In the transmissivity parameterization \(\eta = 1-4p\), one has \(D_p(\rho) = \eta\rho + (1-\eta)I/2\), and the family is a composition semigroup: \(D_{\eta_2}\circ D_{\eta_1} = D_{\eta_1\eta_2}\). If \(p'' < p\) (less noise), then \(\eta'' > \eta\), and \(D_p = D_r\circ D_{p''}\) for the unique \(r\) with \(1-4r = \eta/\eta''\). Quantum data processing then gives \(Q(D_p)\le Q(D_{p''})\), so \(Q(D_p)>0\) already implies \(Q(D_{p''})>0\).

For a **fixed** input \(\rho\), the same composition plus the data-processing inequality for coherent information gives \(I_c(\rho, D_p^{\otimes n}) \le I_c(\rho, D_{p''}^{\otimes n})\). That is the "monotonicity in \(p\) for a fixed input" used in the EVO1 README. **This document treats that argument as standard but not re-proved here.** A reviewer should check the composition law and the direction of the inequality. The exact certificate itself only certifies positivity at one exact \(p\). The extension to all smaller \(p\) stands or falls with this argument, not with the arithmetic in the certificate.

### 1.5 Known bounds (prior work)

Antidegradability (a no-cloning argument) gives \(Q=0\) for \(q\in[1/4, 3/4]\), hence \(q_*\le 1/4\). See e.g. the C11 catalogue entry and the references there. No published converse is known to force \(Q=0\) at any \(q<1/4\).

Lower bounds on \(q_*\) have been obtained from explicit inputs (degenerate codes, later symmetry-restricted searches) with positive coherent information. The catalogue's threshold ladder, and the EVO1 deposit's prior-work section, give the following **per-Pauli** values. Unless noted, earlier ladder entries were evaluated numerically rather than in exact arithmetic.

| Source | Per-Pauli \(p\) | Total \(q=3p\) | Nature of the evidence |
| --- | --- | --- | --- |
| Hashing bound (maximally mixed input) | about 0.063096 | about 0.18929 | closed-form single-letter \(I_c\) |
| Shor and Smolin (1996), later exact enumeration by Fern and Whaley | 0.063452 | 0.190356 | code construction, numerical sign |
| DiVincenzo, Shor and Smolin (1998), arXiv:quant-ph/9706061 | 0.06352 | 0.19056 | code construction, numerical sign |
| Smith and Smolin (2007), arXiv:quant-ph/0604107 | 0.063626 | 0.190878 | code construction, numerical sign |
| Fern and Whaley (2008), arXiv:0708.1597 | 0.0637675 | 0.1913025 | code construction, numerical sign |
| Agarwal et al. (May 2026), arXiv:2605.09138, symmetric-subspace search | 0.064657 | about 0.19397 | the C11 catalogue flags this as numerical, not certified. The EVO1 README also mentions a public n = 45 state R from that work with a **float** threshold of about 0.064912. These two Agarwal numbers should not be conflated. |
| Krohn-Grimberghe (August 2026), arXiv:2608.15870, Zenodo 10.5281/zenodo.21962925, state A, n = 45 | 16239/250000 = 0.064956 | 0.194868 | exact-arithmetic certificate (the catalogue has not independently rerun it) |
| C11-EVO1 deposit, Harish Santhanalakshmi Ganesan, 19 October 2026, Zenodo 10.5281/zenodo.23484691, state EVO1, n = 45 | 32483/500000 = 0.064966 | 0.194898 | same certifier applied to a polish of state A; candidate-specific; not peer reviewed; the catalogue has not rerun it |

Separately, Ahmed, Bhalerao, Lee, Leditzky, Leung, Schaeffer and Smith, arXiv:2609.39747 (v3, 17 November 2026), study the large-n symmetric-subspace limit, identify an emergent bosonic Gaussian thermal attenuator, and report \(q_*\ge 0.2029161\), i.e. per-Pauli \(p\approx 0.067639\). **Convention warning:** that paper's own symbol \(p\) is the catalogue's \(q\) (total flip probability). The C11 catalogue describes this as a numerical lower bound, not a certificate: the final positivity is a floating-point value of about \(10^{-12}\) for a truncated Gaussian coherent information, and the number of channel uses required is not given. **That claim, if correct, would be a stronger numerical lower bound than anything certified in this document, but it is a different kind of evidence.** This work does not rely on it and does not claim to improve on it.

The previously published **certified** record, and the record this work compares against as a certified baseline, is the EVO1 point \(p=32483/500000=0.064966\), \(q=0.194898\).

---

## 2. Our results

### 2.1 What is, and is not, claimed

- **Claimed (n = 80, exact).** There is an explicit 80-qubit, rank-2, permutation-symmetric (Dicke basis) input whose one-shot coherent information on 80 uses of \(D_p\) is certified positive at the exact per-Pauli value \(p=32739/500000=0.065478\), i.e. \(q=0.196434\). The enclosure is \(I_c\in[0.0000000233112665052740,\, 0.0000000562771317993376]\) bits, which lies entirely above zero. Assuming the certifier is sound at n = 80 (see Section 6) and assuming the divisibility argument of Section 1.4, this proves \(Q(D_p)>0\) for all \(p\le 32739/500000\). This is the best certified lower bound recorded in this folder.
- **Also claimed (n = 52, exact).** There is an explicit 52-qubit, rank-2, permutation-symmetric (Dicke basis) input whose one-shot coherent information on 52 uses of \(D_p\) is certified positive at the exact per-Pauli value \(p=2609/40000=0.065225\), i.e. \(q=0.195675\). The enclosure is \(I_c\in[0.0000000265328328582185,\, 0.0000000332576243421453]\) bits, which lies entirely above zero. Assuming the certifier is sound at n = 52 (see Section 6) and assuming the same divisibility argument, this proves \(Q(D_p)>0\) for all \(p\le 2609/40000\). It remains in the record ladder as the previous certified point in this series.
- **Also claimed (n = 45, exact), with a payload caveat.** A different 45-qubit payload, `EVO1-lbfgs-probe.c128`, was certified positive on the author's laptop at \(p=64973/1000000=0.064973\), \(q=0.194919\). The certificate JSON and the payload itself are **not** among the files used to prepare this document. Only the certifier's one-line terminal output and the 16-character payload-hash prefix are available here. A reviewer cannot re-verify that n = 45 point from this document alone.
- **Not claimed.** The exact threshold \(q_*\); any capacity formula; optimality of the state or of n; positivity at the float-search thresholds (those are higher than the certified p and are float64 only). Open Quantum Problem C11 is not solved.

### 2.2 Certified evaluations

| n | Payload | Exact p | Decimal p | q = 3p | Classification | Enclosure of I_c (bits) | Payload SHA-256 (full or 16-char prefix) | Runtime | Where it was run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 45 | EVO1.c128 (prior published record) | 32481/500000 | 0.064962 | 0.194886 | certified-positive | [1.1807161605e-7, 1.2256237431e-7] | 7f11f2f1f58ccc2191be5dd4475d635238e65e0d4c6977002d2bd79a4867c5ae | 8407 s | EVO1 deposit log |
| 45 | EVO1.c128 (prior published record) | 32483/500000 | 0.064966 | 0.194898 | certified-positive | [2.3084062895e-8, 2.7775427735e-8] | same as above | 8361 s | EVO1 deposit log |
| 45 | EVO1-lbfgs-probe.c128 (laptop polish of EVO1; payload **not** on the machine that prepared this document) | 64973/1000000 | 0.064973 | 0.194919 | certified-positive | [2.14333988063405e-8, 2.50311086769703e-8] | prefix only: 2adfadeca8ca23fc | 3869 s | author's laptop, terminal output |
| 52 | n52_best.c128 | 2609/40000 | 0.065225 | 0.195675 | certified-positive | [2.65328328582185e-8, 3.32576243421453e-8] | e5a680c41c5cebe4d4052c1ed01a41c3147a5be5d084ab5fd89f88526386c877 | 8650 s (about 2.40 hours) | author's laptop; certificate JSON is on disk |
| 80 | n80_best.c128 (identical to BEST_n80_p0.065481.c128) | 32739/500000 | 0.065478 | 0.196434 | certified-positive | [2.33112665052740e-8, 5.62771317993376e-8] | 97cd9dc3e67ac3fca40855a9acd99564b5db9bbf06069c4dd0da79215ab12227 | printed 512613 s (about 142 hours; see timer note below) | author's laptop, 4 December 2026; certificate JSON is on disk |

The n = 45 laptop line is the exact terminal output

```
n=45 p=0.064973 (64973/1000000): certified-positive  I_c in [0.0000000214333988063405, 0.0000000250311086769703]  payload sha256 2adfadeca8ca23fc  3869s
```

The n = 52 laptop line is the exact terminal output

```
n=52 p=0.065225 (2609/40000): certified-positive  I_c in [0.0000000265328328582185, 0.0000000332576243421453]  payload sha256 e5a680c41c5cebe4  8650s
```

The certificate file `cert-n52-p065225.json` reproduces those enclosure endpoints (with more digits) and the full SHA-256, whose first 16 hex characters are `e5a680c41c5cebe4`.

The n = 80 laptop line is the exact terminal output

```
n=80 p=0.065478 (32739/500000): certified-positive  I_c in [0.0000000233112665052740, 0.0000000562771317993376]  payload sha256 97cd9dc3e67ac3fc  512613s
```

The certificate file `cert-n80-p065478.json` reproduces those enclosure endpoints (with more digits) and the full SHA-256, whose first 16 hex characters are `97cd9dc3e67ac3fc`. The I_c endpoints are stored as decimal strings, not as rationals. Interpreted as exact decimals they satisfy lower \(> 0\) and upper \(>\) lower, and they equal the certifier's combination \(S_{\mathrm{out}}^{\mathrm{lower}}-S_{\mathrm{joint}}^{\mathrm{upper}}\) and \(S_{\mathrm{out}}^{\mathrm{upper}}-S_{\mathrm{joint}}^{\mathrm{lower}}\) to all 50 stored digits. The exact noise is \(p=32739/500000=0.065478\) and \(q=3p=98217/500000=0.196434\).

**Timer note.** The printed runtime 512613 s is about 142.4 hours. That is longer than the wall-clock span of the successful run, which was started the night of 1 December 2026 and finished on 4 December 2026 (about three days). The figure comes from `time.perf_counter()` in `certify.py`. It should be treated as a timer quirk, not as a precise wall-clock measurement. Earlier attempts at the same command were interrupted (`KeyboardInterrupt`) before this successful run.

**Distinction about the n = 45 polish.** The laptop certificate used `EVO1-lbfgs-probe.c128`, produced by an L-BFGS polish of EVO1 in a separate Claude Code session on the author's machine. Independently, the search machine used for the n = 46 to 80 sweep produced its own L-BFGS polish of EVO1, saved as `results/n45_best.c128`, with SHA-256

```
1e56f9022fa1c1a8952c05b505853a3be86c0bd126a438fe60bed8e9e43404aa
```

That box file is **not** the laptop payload (different hash prefix). Its float threshold is about 0.06497446, but the 6-decimal safe point with float \(I_c\ge 3\times 10^{-8}\) is p = 0.064972, which does **not** beat the laptop's certified p = 0.064973. The n = 52 and larger states were lifted from this box polish (via an n = 48 pad_low seed), not from the missing laptop payload.

### 2.3 Gains, relative to certified records only

| Comparison | \(\Delta p\) | \(\Delta q\) |
| --- | --- | --- |
| n = 80 certified vs published EVO1 (0.064966 / 0.194898) | +0.000512 | +0.001536 |
| n = 80 certified vs this author's n = 45 laptop certificate (0.064973 / 0.194919) | +0.000505 | +0.001515 |
| n = 80 certified vs this author's n = 52 certificate (0.065225 / 0.195675) | +0.000253 | +0.000759 |
| n = 80 certified vs Krohn-Grimberghe state A (0.064956 / 0.194868) | +0.000522 | +0.001566 |
| n = 52 certified vs published EVO1 (0.064966 / 0.194898) | +0.000259 | +0.000777 |
| n = 52 certified vs this author's n = 45 laptop certificate (0.064973 / 0.194919) | +0.000252 | +0.000756 |
| n = 52 certified vs Krohn-Grimberghe state A (0.064956 / 0.194868) | +0.000269 | +0.000807 |

The known upper bound remains \(q_*\le 0.25\). The gap from q = 0.196434 to 0.25 is still large. The uncertified arXiv:2609.39747 figure q = 0.2029161, if taken at face value, also sits above this certified point.

### 2.4 Float-only search table (not certificates)

A float64 sweep produced candidate states for n = 45, 48, 52, 56, 60, 65, 70, 75, 80. For each n, a float threshold (secant root of \(I_c(p)=0\)) and a conservative 6-decimal "p_safe" with float \(I_c\ge 3\times 10^{-8}\) were recorded, then cross-checked with the deposit's untouched `coh_info.py` in two Fibonacci-sphere bases. **These rows are not exact certificates.** The full table is in Appendix C. The n = 52 certified p equals that row's p_safe. The n = 80 certification was run at p = 0.065478, slightly below that row's p_safe = 0.065481, for enclosure headroom (see Section 4.8), and returned `certified-positive`.

---

## 3. The state ansatz and how the computation is reduced

### 3.1 Rank-2 permutation-symmetric inputs

The input is supported on the n-qubit symmetric (Dicke) subspace. Two (generally unnormalised) vectors \(\psi_0,\psi_1\in\mathbb{C}^{n+1}\) supply amplitudes in the Dicke basis \(\{|D_k^n\rangle\}_{k=0}^n\), where \(|D_k^n\rangle\) is the normalised uniform superposition of all computational-basis strings of Hamming weight k. The density operator used by the certifier and by the evaluators is

\[
\rho \;=\; \frac{|\psi_0\rangle\langle\psi_0| + |\psi_1\rangle\langle\psi_1|}{\operatorname{Tr}\bigl(|\psi_0\rangle\langle\psi_0| + |\psi_1\rangle\langle\psi_1|\bigr)}.
\]

This is **not** in general an equal-weight mixture. Equal weights would require \(\|\psi_0\|=\|\psi_1\|\). Direct measurement of the files shows that this is not the case: for `n52_best.c128` the two Euclidean row norms are about 0.65887 and 0.75226; EVO1 and the box `n45_best.c128` are similarly unbalanced. The mixture weights are the squared row norms, after the joint trace normalisation above. The certificate's own convention string is `rank-two-density-from-two-Dicke-rows-normalized-by-exact-trace`.

The certifier additionally checks that the 2 by 2 Gram determinant of the two rows is strictly positive, so the state is genuinely rank 2, and it interprets every amplitude as the exact dyadic rational represented by its IEEE binary64 encoding (`Fraction.from_float` on each real and imaginary part).

### 3.2 Payload format

A `.c128` payload is a little-endian `complex128` (`<c16`) array of shape `(2, n+1)`, 16 bytes per entry, so the file size is \(2(n+1)\times 16\) bytes (1696 bytes for n = 52; 2592 bytes for n = 80). Rows may be unnormalised. Companion `.json` files store the same amplitudes in text, plus search metadata. For n = 52: `p_float_threshold = 0.06523148718498004`, seed `seeds/n48_pad_low.json`, lift mode `pad_low`; certification was run at the slightly lower exact value 2609/40000 = 0.065225, not at the float threshold. For n = 80: `p_float_threshold = 0.06548587528618427`, same seed and lift; certification was run at 32739/500000 = 0.065478. The files `n80_best.c128` and `BEST_n80_p0.065481.c128` are byte-identical.

### 3.3 Schur-Weyl block structure

Because both the n-fold depolarizing channel and a symmetric-subspace input commute with permutations, the relevant operators block-diagonalize under the Schur-Weyl decomposition of \((\mathbb{C}^2)^{\otimes n}\). Blocks are labelled by an integer \(f\) running from \(\lceil(n+1)/2\rceil\) to \(n\). The SU(2) irrep degree is \(d=2f-n\), and the Specht multiplicity is

\[
m_f \;=\; \binom{n+1}{f+1}\,\frac{d+1}{n+1},
\]

which is an integer. On each block one forms a joint (reference plus output) matrix \(B_f\) of size \(2(d+1)\) and its partial trace over the rank-2 reference, of size \(d+1\). Then

\[
I_c \;=\; \sum_f m_f \Bigl( H(\operatorname{Tr}_{\mathrm{ref}} B_f) - H(B_f) \Bigr),
\]

with \(H(X)=-\operatorname{Tr} X\log_2 X\) on the unnormalised blocks. This reduces an exponential-in-n object to a sum over \(O(n)\) blocks of size \(O(n)\). The formula is the one used in arXiv:2605.09138 and in Appendix E of arXiv:2608.15870, and it is implemented independently in three codes: the deposit evaluator `coh_info.py`, the search evaluator `fastci.py`, and the exact certifier `depolarizing_capacity_rank_two_v1.py`.

`coh_info.py` extracts block entries by a coherent-state generating function, converting Dicke amplitudes to a Fibonacci-sphere coherent-state basis by a linear solve (or, optionally, an equatorial roots-of-unity basis). The deposit README warns that the equatorial DFT basis is exact in exact arithmetic but loses about 12 digits in float64 at n = 45, which is why two Fibonacci offsets (0.0 and 0.371) are used as a cross-check.

`fastci.py` uses the same block formula but builds a state-independent kernel directly as polynomials with positive coefficients, stored sparsely with the magnetisation selection rule \(k-l=x-y\). It never solves a coherent-state basis, so it does not suffer that conditioning loss. Gradients of \(I_c\) with respect to the amplitudes are computed analytically from the spectral decomposition of each block (plus the chain rule through normalisation).

The exact certifier also avoids interpolation bases. It reduces every block entry to a finite sum of rationals times square roots of positive rationals, encloses the square roots by 224-bit rational bisection, and encloses spectra and entropies by exact dyadic replay, a polar-factor bound, Gershgorin component counting, and rational logarithm bounds (see Section 4.8).

---

## 4. Exactly how the work was done

### 4.1 Baseline: download and checksums

The starting artifact is the C11-EVO1 deposit (Zenodo 10.5281/zenodo.23484691): state EVO1, two exact certificates, the Krohn-Grimberghe certifier, and the float evaluator. On the copy used for this work, the deposit's `SHA256SUMS` file includes (among others)

```
7f11f2f1f58ccc2191be5dd4475d635238e65e0d4c6977002d2bd79a4867c5ae  payloads/EVO1.c128
8deb4ef55977ac95e902748e87d945ab264dfcc9f35931bc115307e3a8a08a99  exact/certify.py
ce75b1df1b327726e58a92b8926c9843cd9e668176340799a905ec5c3cd1ae34  exact/depolarizing_capacity_rank_two_v1.py
6c606376403982ced18799611fb602f5aae8dcb8c211444e78a99f13c264581a  exact/physics_proof_harness/depolarizing_capacity.py
3edeb44e06540a147d51863185588b9a2318705faa52058a2c31eda72d998400  evaluator/coh_info.py
1df2e00c06b2614cd04a5bfc7bede040da2d3fc1dd49e7138e201c101aab266f  payloads/A.c128
```

These hashes were recomputed from the files on disk while writing this document and matched `SHA256SUMS`. The EVO1 certificate logs in the deposit are

```
n=45 p=0.064962 (32481/500000): certified-positive  I_c in [0.0000001180716160502026, 0.0000001225623743113072]  payload sha256 7f11f2f1f58ccc21  8407s
n=45 p=0.064966 (32483/500000): certified-positive  I_c in [0.0000000230840628951893, 0.0000000277754277351953]  payload sha256 7f11f2f1f58ccc21  8361s
```

### 4.2 Float validation of EVO1, and an independent fast evaluator

The deposit's `verify_float.py` / `coh_info.py` reports, at the two certified EVO1 points, float values that sit inside the exact enclosures (deposit README: \(1.2062\times 10^{-7}\) and \(2.5763\times 10^{-8}\) bits, both Fibonacci bases). The deposit also records that `coh_info.py` was previously checked against a brute-force \(2^n\) calculation at n = 3 (agreement \(10^{-14}\)) and against the Zenodo certificates of states A and R.

A faster float64 evaluator, `fastci.py`, was then written for the search (analytic gradients, no coherent-state solve). A validation script `validate.py` compares it to the untouched `coh_info.py`. The original run's transcript was not saved in the workspace; the same script was re-run while preparing this document, with result:

```
n 3 0.07566046334527099 0.07566046334527166 -6.661338147750939e-16
 grad check 0.16180219136741059 0.1618021908181419
n 8 0.11713172680963449 0.11713172680963793 -3.4416913763379853e-15
 grad check 0.14288602344370016 0.1428860231313577
EVO1 n=45 p=32483/500000: I_c=2.5763203175e-08 trace=1.000000000000002 build 0.34s val 0.058s val+grad 0.083s
```

So at n = 3 and n = 8, on a random rank-2 state at p = 0.05 (seed 1), `fastci.Kernel.value` and `coh_info.coherent_information` agree to about \(10^{-15}\). The analytic gradient matches a central finite-difference probe to a few times \(10^{-10}\), which is the expected scale for a step of \(10^{-6}\). At the published EVO1 point, `fastci` gives \(I_c=2.5763203175\times 10^{-8}\), inside the exact enclosure \([2.3084062895\times 10^{-8},\, 2.7775427735\times 10^{-8}]\).

A further cross-check of EVO1 at p = 0.064966, saved in `logs_evo1_crosscheck.txt` and `results/summary.json`, is:

| Evaluator | \(I_c\) (bits) |
| --- | --- |
| fastci | 2.576320317501592e-08 |
| coh_info, Fibonacci offset 0.0 | 2.5763215144025144e-08 |
| coh_info, Fibonacci offset 0.371 | 2.5763209080624495e-08 |

The two Fibonacci bases differ by about \(6\times 10^{-16}\); fastci differs from either by about \(10^{-15}\). All three lie inside the exact enclosure.

### 4.3 L-BFGS polish at n = 45

EVO1 itself was produced (in the deposit) by a checkpointing Adam polish of Krohn-Grimberghe's state A, about 5600 gradient steps, raising p by \(10^{-6}\) whenever float \(I_c\) exceeded \(2\times 10^{-9}\). That search is documented in the deposit's `search/` folder and is not repeated here.

Two later L-BFGS polishes of EVO1 were performed:

1. **Laptop, separate Claude Code session:** payload `EVO1-lbfgs-probe.c128`, later certified at p = 0.064973 (Section 2.2). This file is not on the disk used for this write-up.
2. **Box search used for lifting:** script `n45.py` loads EVO1, estimates its float threshold (log: 0.06496708438879424, close to the deposit's about 0.0649671), then runs `climb` (alternate L-BFGS at a slightly raised p, and secant re-estimation of the threshold) for up to 12 rounds, 500 iterations, 900 s cap. The log `logs_n45.txt` ends at `final 0.06497446425886294`, saved as `results/n45_best.c128`.

L-BFGS used `scipy.optimize.minimize` with method `L-BFGS-B`, analytic gradients from `fastci`, and renormalisation of the state (the optimiser actually parameterises real and imaginary parts; `fastci` applies the chain rule through \(\psi\mapsto\psi/\|\psi\|\)).

### 4.4 Lifting to larger n, and the seed comparison

Four lift modes are implemented in `c11lib.lift`:

- `pad_low`: zero-pad on the low Dicke index, aligning the high-k tail (`out[:, n_new-n:] = psi`).
- `pad_high`: zero-pad on the high index, aligning the low-k head.
- `pad_mid`: centre the old amplitudes.
- `resample`: linearly interpolate each row onto the k/n grid of the new length.

Script `seeds.py` lifts a source state, evaluates \(I_c\) at p = 0.0649, runs 400 L-BFGS steps at that p, and re-estimates the float threshold. Results, from `logs_seeds_46.txt` and `logs_seeds_48.txt`:

| n | mode | I_c before opt (p = 0.0649) | I_c after 400 steps | float threshold |
| --- | --- | --- | --- | --- |
| 46 | pad_low | +2.394e-06 | +2.9291e-06 | 0.06497789 |
| 46 | pad_high | -2.123e-05 | -1.0153e-06 | 0.06045690 |
| 46 | pad_mid | -2.123e-05 | -1.0153e-06 | 0.06045690 |
| 46 | resample | +2.640e-06 | +2.9637e-06 | 0.06497201 |
| 48 | pad_low | +3.610e-06 | +4.9294e-06 | 0.06501000 |
| 48 | pad_high | -6.448e-05 | -9.4563e-07 | 0.06001088 |
| 48 | pad_mid | -4.397e-05 | -9.8268e-07 | 0.06044505 |
| 48 | resample | -8.841e-05 | +4.1129e-06 | 0.06498336 |

`pad_low` is the clear winner at n = 48 (threshold 0.06501000 versus 0.06498336 for resample and about 0.060 for the other pads). All subsequent sweeps were therefore seeded from `seeds/n48_pad_low.json` with lift mode `pad_low`.

### 4.5 The sweep procedure (`sweep_n.py`)

Usage:

```
python sweep_n.py N SEED(.c128|.json) LIFTMODE TMAX_SECONDS [ITERS_PER_ROUND]
```

The driver lifts the seed if needed, estimates a starting float threshold, then loops until the wall-clock budget is exhausted: L-BFGS at \(p = p_{\mathrm{best}}+2\times 10^{-6}\) for `ITERS_PER_ROUND` steps (default 400), re-estimate the threshold, and keep the state if the threshold improved by more than \(10^{-9}\). If a round uses fewer than the maximum iterations and does not improve, the loop stops early. The starting p used to test the lifted seed is 0.0649, falling back to 0.0645 if \(I_c\le 0\).

Every completed sweep used seed `seeds/n48_pad_low.json`, mode `pad_low`, 400 iterations per round, and a time budget of about 40 minutes (the logs end between 2407 s and 2589 s; a round is allowed to finish after the budget). Summary of `logs_sweep_*.txt`:

| n | starting float threshold after lift | rounds completed | final float threshold | wall time of last round |
| --- | --- | --- | --- | --- |
| 52 | 0.06507551 | 42 | 0.06523149 | 2407 s |
| 56 | 0.06511789 | 32 | 0.06530631 | 2417 s |
| 60 | 0.06514673 | 24 | 0.06536588 | 2410 s |
| 65 | 0.06517103 | 18 | 0.06542243 | 2535 s |
| 70 | 0.06518712 | 14 | 0.06545622 | 2589 s |
| 75 | 0.06519799 | 10 | 0.06546806 | 2504 s |
| 80 | 0.06520541 | 8 | 0.06548588 | 2580 s |

The saved caveat in `results/summary.json` notes that n \(\ge\) 65 was still climbing when the budget expired, so those float thresholds are not claimed to be local maxima.

### 4.6 Cross-check with untouched `coh_info.py`

Script `final_check.py` (and `crosscheck.py`) reloads each best payload, recomputes the float threshold, chooses p_safe as below, and evaluates \(I_c\) with `fastci` and with `coh_info.py` at Fibonacci offsets 0.0 and 0.371. The n = 52 row, from `logs_final_52.txt` / `results/summary.json`, at p_safe = 0.065225, is:

| Quantity | Value |
| --- | --- |
| I_c, fastci | 3.163469921221439e-08 |
| I_c, Fibonacci 0.0 | 3.16346974159743e-08 |
| I_c, Fibonacci 0.371 | 3.163469878908416e-08 |
| basis difference | 1.373e-15 |
| trace minus 1 (two bases) | -4.11e-15, -1.44e-15 |
| hermiticity residual | 2.27e-20 |
| most negative eigenvalue | -4.75e-20 |
| condition numbers | 5.04355, 5.04355 |

The two bases and fastci agree at about \(10^{-15}\). The later exact enclosure at the same p is \([2.65328328582185\times 10^{-8},\, 3.32576243421453\times 10^{-8}]\); the three float values all sit inside it. Cross-check tables for the other n are in Appendix C. The largest basis difference in the whole sweep is \(1.82\times 10^{-14}\) at n = 70.

### 4.7 Choice of p_safe (the 3e-8 margin)

From `final_check.py`:

```
ps = floor(p_float_threshold * 1e6) / 1e6
while ic(psi, ps) < 3e-8:
    ps = round(ps - 1e-6, 6)
```

That is: the largest 6-decimal p whose float \(I_c\) is at least \(3\times 10^{-8}\) bits. The margin is a hedge against (i) float64 error and (ii) the exact enclosure width, which is several times \(10^{-9}\) already at n = 45 and grows with n. It is a search heuristic, not part of the certificate. Certification is a separate exact evaluation at that exact decimal (or, for n = 80, a slightly smaller one).

### 4.8 Exact certification, and the n > 45 family-label limit

#### What the certifier does

Driver, unchanged from the EVO1 deposit, `exact/certify.py`:

```
python -u certify.py STATE.c128 P_DECIMAL [out.json]
```

It loads the little-endian payload, sets n = (number of columns) - 1, hashes the raw payload bytes with SHA-256, converts the decimal string to a rational by `Fraction(Decimal(p))`, and calls `certified_coherent_information` in `depolarizing_capacity_rank_two_v1.py`. That function, for each irrep block:

1. Interprets amplitudes as exact dyadic rationals and normalises by the exact total trace.
2. Writes each block entry as a finite rational combination of square roots (the roots-of-unity coefficient extraction is contracted to a combinatorial sum in `_irrep_rational_coefficient` and `_entry_kernel`). Square roots of positive rationals are enclosed by 224-bit bisection (`_sqrt_bounds`).
3. Accumulates a complex interval for each entry, symmetrizes to a Hermitian centre plus a radius matrix, and maps the radius to a Frobenius interval error.
4. Converts the exact Hermitian centre to binary64, takes a numerical eigendecomposition, and **accounts for** the conversion and the non-exact orthonormality of the numerical eigenvectors with a polar-factor bound plus a Gershgorin disc (dimension times a total transform error, plus the off-diagonal row sum). If the computed basis is not invertible enough (orthogonality Frobenius \(\ge 1\)), the checker raises an error and fails closed. Overlapping discs are merged into components with multiplicity.
5. Encloses \(-\lambda\log_2\lambda\) on each component by directed rational logarithm bounds (artanh series on [1, 2], 96 terms, 70 decimal digits in the series grid, 50-digit directed accumulation of the weighted sum).
6. Multiplies by the exact integer Specht multiplicity and sums. The coherent-information enclosure is
   \[
   [S_{\mathrm{out}}^{\mathrm{lower}} - S_{\mathrm{joint}}^{\mathrm{upper}},\; S_{\mathrm{out}}^{\mathrm{upper}} - S_{\mathrm{joint}}^{\mathrm{lower}}].
   \]
7. Checks that the enclosed global trace contains 1; otherwise it fails closed.
8. Classifies the result as `certified-positive` if the lower bound is strictly greater than 0, `certified-negative` if the upper bound is strictly less than 0, and `certified-straddles-zero` otherwise.

Numpy is used to read the payload and to obtain a numerical eigenbasis; the error of that step is supposed to be enclosed, not ignored. A reviewer should treat the soundness of steps 4 and 5 as part of the audit of the published certifier, not as something this work added or subtracted.

#### The n > 45 limit: what was, and was not, changed

In `depolarizing_capacity_rank_two_v1.py` the following constants are hardcoded:

```
FAMILY_ID = "full-symmetric-rank-two-n24-45-v1"
ALLOWED_N = tuple(range(24, 46))   # integers n = 24, 25, ..., 45
MAX_PAYLOAD_BYTES = 2 * (45 + 1) * 16
```

`ALLOWED_N` is checked in three places: `load_coefficients`, `certified_coherent_information`, and `validate_whole_return`. If n is outside that range, the checker raises `RankTwoCapacityError("block-length-out-of-family")`. The mathematical kernels themselves are parameterized by n and contain no other hard n = 45 cutoff in the arithmetic (binomial coefficients, factorials, irrep ranges, Specht formula, and interval logic are all written in terms of the given n). `MAX_PAYLOAD_BYTES` is used only on the "whole return" validation path, which `certify.py` does not invoke.

The EVO1 deposit's own driver `certify.py` already contains this patch, and the file on disk still has the deposit SHA-256 `8deb4ef55977ac95e902748e87d945ab264dfcc9f35931bc115307e3a8a08a99`:

```
if n not in rt.ALLOWED_N:
    rt.ALLOWED_N = tuple(range(3, 81))  # the authors' policy constant, not a mathematical restriction
```

**This is the only modification of the certifier's runtime behaviour used for the n = 52 and n = 80 runs.** It is not a later local edit: it is in the published EVO1 deposit driver. The arithmetic module `depolarizing_capacity_rank_two_v1.py` is byte-identical to the deposit (SHA-256 `ce75b1df...`). No formula, precision parameter (224-bit square roots, 50-digit accumulation, 96 log terms), or classification rule was changed.

What the patch does **not** do:

- It does not change `FAMILY_ID`, `RUN_ID`, or `CONDITION_ID`. Consequently every evaluation JSON, including the n = 52 certificate, is still stamped `family_id = "full-symmetric-rank-two-n24-45-v1"`. That is a leftover label, not a demonstration that n = 52 belongs to the original author's n = 24 to 45 campaign, and not a proof that the arithmetic remains sound at n = 52.
- It does not enlarge `MAX_PAYLOAD_BYTES`. That constant is irrelevant to the `certify.py` path, because payload size is checked as `2*(n+1)*16` after `ALLOWED_N` has been replaced.
- It does not touch `physics_proof_harness/depolarizing_capacity.py`. That file has a separate `CERTIFIED_DIRECT_MAX_N = 5` family used by a different API. The rank-two certifier only imports generic exact linear-algebra helpers from it (`_gaussian_multiply`, `_frobenius_upper`, `_matrix_multiply_exact`, `_adjoint_exact`).

The comment in `certify.py` ("policy constant, not a mathematical restriction") is a claim by the EVO1 deposit authors. **A reviewer should not accept it on trust.** The formulas look n-general, and the checker failed closed on no n = 52 invariant that we can see (in particular the global trace at n = 52 encloses 1 with radius about \(3.36\times 10^{-52}\), and the run printed `certified-positive` rather than raising). That is not by itself a proof of soundness at n > 45. Specific concerns are collected in Section 6.

Empirical enclosure widths, for orientation only:

| n | p used | Enclosure width (bits) | Source |
| --- | --- | --- | --- |
| 24 | 0.05 | about 6.03e-10 | this project's certtiming log, at a much smaller p where I_c is order 0.01 |
| 32 | 0.05 | about 1.28e-09 | same |
| 45 | 0.064966 (EVO1) | about 4.69e-09 | EVO1 certificate |
| 45 | 0.064973 (laptop polish) | about 3.60e-09 | laptop terminal line |
| 52 | 0.065225 | about 6.72e-09 | n = 52 certificate |
| 80 | 0.065478 | about 3.30e-08 | n = 80 certificate |

`results/summary.json` records an extrapolation that the width grows roughly like \(n^3\) and may be about \(2.6\times 10^{-8}\) at n = 80. That is why the n = 80 certification was run at p = 0.065478 rather than at p_safe = 0.065481, with a note in that file that float \(I_c\) at 0.065478 was about \(4.9\times 10^{-8}\). **The \(4.9\times 10^{-8}\) figure is taken from that caveat string; it was not recomputed while writing this document.** The actual certified enclosure width at n = 80 is about \(3.30\times 10^{-8}\), a little wider than that extrapolation, and the certified lower bound is about \(2.33\times 10^{-8}\), so the positivity margin is less than one enclosure width. The interval still lies entirely above zero.

#### Exact commands used on the author's laptop (PowerShell)

From the deposit `exact/` directory:

```
python -u certify.py ..\..\probe\EVO1-lbfgs-probe.c128 0.064973 ..\..\probe\cert-p064973.json
python -u certify.py ..\..\probe\n52_best.c128 0.065225 ..\..\probe\cert-n52-p065225.json
python -u certify.py ..\..\probe\BEST_n80_p0.065481.c128 0.065478 ..\..\probe\cert-n80-p065478.json
```

The first two printed the `certified-positive` lines quoted in Section 2.2. The third later printed the n = 80 `certified-positive` line also quoted in Section 2.2, after earlier attempts were interrupted. The n = 52 and n = 80 certificate JSON files produced by the second and third commands are summarised in Section 5. The exact certifier was not re-run on n = 52 or n = 80 while preparing or updating this document.

A reviewer who can spend a few hours on one CPU core can reproduce the n = 52 line from the public certifier plus `n52_best.c128`. Reproducing the n = 80 line takes substantially longer (the laptop printed 512613 s; see the timer note in Section 2.2). Requirements, per the EVO1 README, are Python >= 3.10, the standard library, and numpy (used to read the payload and for the numerical eigenbasis). Peak RAM at n = 45 was about 850 MB; n = 52 and n = 80 will be higher but should remain modest.

---

## 5. Contents of the certificates

### 5.1 The n = 52 certificate

File: `cert-n52-p065225.json` (1,846,620 bytes). SHA-256:

```
cff4d52bf0954ac315c2a9512b64180617835ac213b2ec92f5fa9877f7fdf335
```

It is an `evaluation-v1` document from the certifier, not the flattened "replay" format mentioned in the EVO1 README. Re-verification is by re-running the certifier, not by a separate replay verifier.

Key fields, copied from the file:

| Field | Value |
| --- | --- |
| schema | physics-proof-harness/depolarizing-capacity-rank-two-v1/evaluation-v1 |
| task_id | depolarizing-capacity-threshold-improvement-rank-two-v1 |
| family_id | full-symmetric-rank-two-n24-45-v1 |
| candidate_id | n52_best |
| coefficient_payload_sha256 | e5a680c41c5cebe4d4052c1ed01a41c3147a5be5d084ab5fd89f88526386c877 |
| n | 52 |
| p_per_pauli | "0.065225" |
| p_exact | 2609/40000 |
| classification | certified-positive |
| coherent_information_bits.lower | 0.00000002653283285821853174502758790731294337682493 |
| coherent_information_bits.upper | 0.00000003325762434214532335422630937243390938292789 |
| output_entropy_bits | [30.86944116747564835923..., 30.86944116798757715630...] |
| joint_entropy_bits | [30.86944113472995281416..., 30.86944114094281550101...] |
| resources.irrep_blocks | 27 (first_row = 26 through 52, degrees 0 through 52) |
| resources.maximum_output_dimension | 53 |
| resources.maximum_joint_dimension | 106 |
| resources.square_root_bits | 224 |
| resources.directed_accumulation_decimal_digits | 50 |
| claim_boundary | "candidate-specific positive coherent information only; no optimized threshold, family completeness, full capacity, zero-capacity, superactivation, novelty, or priority claim" |

The global-trace centre is a ratio that equals 1 in floating-point evaluation at ordinary precision, with radius about \(3.36\times 10^{-52}\), and the exact inequality (centre minus radius) \(\le 1\le\) (centre plus radius) holds.

**The family_id oddity.** The label `full-symmetric-rank-two-n24-45-v1` is a constant compiled into the certifier. It was not updated when `ALLOWED_N` was widened by `certify.py`, and it does not change with n. Seeing that string on an n = 52 certificate is expected, and it is potentially misleading. It should be read as leftover metadata from the original n = 24 to 45 artifact, not as a family-membership proof and not as a restriction that was silently re-imposed.

The payload hash in the certificate matches a direct SHA-256 of `n52_best.c128` (the copy used for this document is byte-identical to the search output `results/n52_best.c128`).

### 5.2 The n = 80 certificate

File: `cert-n80-p065478.json` (4,028,414 bytes after converting the laptop's CRLF line endings to LF for this repository). SHA-256 of the repository file:

```
30c5459407cd30b5cd777a13d26359774e61de8d4754b0c916cf266581f507a4
```

The laptop original, written by `json.dumps` on Windows, used CRLF and was 4,057,722 bytes with SHA-256 `d7996d7014e09e8e64bf140672dc889530726576adf5d9b20df36d118c17a1cb`. The two files differ only by line endings; every JSON field is identical. The payload SHA-256 is independent of the certificate's line endings.

It is an `evaluation-v1` document from the certifier, not the flattened "replay" format mentioned in the EVO1 README. Re-verification is by re-running the certifier, not by a separate replay verifier.

Key fields, copied from the file:

| Field | Value |
| --- | --- |
| schema | physics-proof-harness/depolarizing-capacity-rank-two-v1/evaluation-v1 |
| task_id | depolarizing-capacity-threshold-improvement-rank-two-v1 |
| family_id | full-symmetric-rank-two-n24-45-v1 |
| candidate_id | BEST_n80_p0.065481 |
| coefficient_payload_sha256 | 97cd9dc3e67ac3fca40855a9acd99564b5db9bbf06069c4dd0da79215ab12227 |
| n | 80 |
| p_per_pauli | "0.065478" |
| p_exact | 32739/500000 |
| classification | certified-positive |
| coherent_information_bits.lower | 0.00000002331126650527400136579897533094691554479214 |
| coherent_information_bits.upper | 0.00000005627713179933764086238533495706456255384459 |
| output_entropy_bits | [46.73816908896250683086..., 46.73816909101644888281...] |
| joint_entropy_bits | [46.73816903473931708347..., 46.73816906565124032559...] |
| resources.irrep_blocks | 41 (first_row = 40 through 80, even degrees 0 through 80) |
| resources.maximum_output_dimension | 81 |
| resources.maximum_joint_dimension | 162 |
| resources.square_root_bits | 224 |
| resources.directed_accumulation_decimal_digits | 50 |
| claim_boundary | "candidate-specific positive coherent information only; no optimized threshold, family completeness, full capacity, zero-capacity, superactivation, novelty, or priority claim" |

The I_c lower endpoint, read as an exact decimal, is strictly greater than 0. The two I_c endpoints coincide exactly (to all 50 stored digits) with \(S_{\mathrm{out}}^{\mathrm{lower}}-S_{\mathrm{joint}}^{\mathrm{upper}}\) and \(S_{\mathrm{out}}^{\mathrm{upper}}-S_{\mathrm{joint}}^{\mathrm{lower}}\). The exact global-trace centre is a ratio that equals 1 in ordinary floating-point evaluation, with \(|\mathrm{centre}-1|\approx 1.04\times 10^{-46}\) and radius about \(8.99\times 10^{-44}\), and the exact inequality (centre minus radius) \(\le 1\le\) (centre plus radius) holds.

**The family_id oddity, again.** The same leftover label `full-symmetric-rank-two-n24-45-v1` appears on the n = 80 certificate, as expected. The `candidate_id` is the original search filename stem `BEST_n80_p0.065481`; certification was at the slightly lower p = 0.065478. That is a naming detail, not a mismatch of the payload.

The payload hash in the certificate matches a direct SHA-256 of `n80_best.c128` and of `BEST_n80_p0.065481.c128` (the two files are byte-identical, and they match the search output `results/n80_best.c128` / `results/BEST_n80_p0.065481.c128`).

---

## 6. Threats to validity, and what a reviewer should check

This section is the most important part of the audit.

### 6.1 Soundness of the certifier at n > 45 (primary concern)

The published Krohn-Grimberghe checker advertised a family of block lengths n = 24 to 45. The n = 52 and n = 80 certificates exist only because the EVO1 driver assigns `ALLOWED_N = tuple(range(3, 81))` when n is outside that range (n = 80 is the largest integer in that widened range). If there is a mathematical or numerical reason for the original limit, the n = 52 and n = 80 results could be unsound even though the program printed `certified-positive`.

Points in favour of soundness, which are not a proof:

- The arithmetic is written in terms of a general n; Python `math.comb` and `math.factorial` are exact integers.
- Interval parameters (224-bit square roots, directed logs, 50-digit accumulation) do not depend on n.
- The n = 52 and n = 80 runs did not trip the fail-closed checks (trace enclosure, non-invertible eigenbasis, spectrum outside [0, 1] in a way that inverts an interval).
- For n = 52, the float evaluations at the same p sit inside the exact enclosure, and the enclosure width is a modest increase from n = 45 (about 4.7e-9 to about 6.7e-9), with the lower bound still about four widths above zero.
- For n = 80, the enclosure width is about \(3.30\times 10^{-8}\) and the lower bound is about \(2.33\times 10^{-8}\), so the positivity margin is thinner than at n = 52 (less than one enclosure width). The interval still lies entirely above zero.

Points a reviewer should press:

- The original author's `ALLOWED_N` and the leftover `family_id` may reflect a tested range, not an arbitrary label. This work did not obtain an independent proof that every enclosure lemma remains valid at n = 52 or n = 80. That residual risk is more material at n = 80 than at n = 52.
- Step 4 of the certifier uses a binary64 eigendecomposition whose error is then bounded. At n = 52 the largest joint block is 106 by 106; at n = 80 it is 162 by 162. If the polar / Gershgorin accounting is slightly incomplete, the defect would be more dangerous at larger dimension, and more dangerous when \(I_c\) itself is only a few times \(10^{-8}\).
- Enclosure width grows with n. A too-narrow (i.e. unsound) enclosure is the failure mode that could create a false `certified-positive`. A merely conservative (too wide) enclosure would, if anything, make positivity harder to certify.
- This write-up did not re-run the n = 52 or n = 80 certifier. A reviewer who can should, especially at n = 80.

### 6.2 The monotonicity / divisibility argument

The certificate is at one exact p. The statement "Q > 0 for all smaller p" uses the semigroup property of the depolarizing family plus data processing (Section 1.4). A reviewer should check that composition law and should not treat it as having been proved inside the certificate JSON.

### 6.3 Payload hash matching

For n = 52, the full SHA-256 of `n52_best.c128` matches the certificate field `coefficient_payload_sha256` and the 16-character prefix printed by the certifier. For n = 80, the full SHA-256 of `n80_best.c128` (and of the identical `BEST_n80_p0.065481.c128`) likewise matches the certificate field and the printed prefix `97cd9dc3e67ac3fc`. For the laptop n = 45 point, only a 16-character prefix is available here, and the payload is missing, so that point cannot be re-verified from this document.

### 6.4 Is the coherent-information enclosure rigorous?

If the published certifier is sound, yes: the lower and upper bounds are directed, classification requires the lower bound to be strictly positive, the n = 52 lower bound is about \(2.65\times 10^{-8}\), and the n = 80 lower bound is about \(2.33\times 10^{-8}\). At n = 80 the enclosure is wider (about \(3.30\times 10^{-8}\)), so the lower bound sits closer to zero relative to the interval width than at n = 52. The enclosure is not a high-precision evaluation of the exact real number \(I_c\); it is an interval that is supposed to contain it. Float values agreeing with the interval is a consistency check, not a substitute for the interval proof.

### 6.5 Float versus exact

Search, lifting, p_safe, and the n = 46 to 80 table are float64. They can be used to propose a p and a state. They cannot certify positivity. In particular, the float thresholds (for n = 52, about 0.06523149) are **not** claimed. Only exact `certified-positive` evaluations are claimed, and only at the p at which they were run.

### 6.6 Unrefereed status, and relation to other claims

The EVO1 deposit, the Krohn-Grimberghe paper, and this work are unrefereed as of this write-up. The C11 catalogue had not rerun the EVO1 certificates. The arXiv:2609.39747 bound, if correct, is numerically stronger and is also not a certificate. Nothing here closes C11.

### 6.7 AI assistance (disclosure)

AI tools were used extensively: the EVO1 state itself was found by an autonomous agent (deposit provenance: Claude Sonnet 5.5); a later n = 45 L-BFGS polish was done in a Claude Code session on the author's laptop; the search code (`fastci.py`, `c11lib.py`, `sweep_n.py`, and related scripts) and the n = 48 to 80 optimisation were written and run with AI assistance (including Grok Bot). Certification uses the published exact certifier, with only the `ALLOWED_N` widening already present in the EVO1 `certify.py` driver. No amplitude in the n = 52 or n = 80 payload was edited by hand. This document was also prepared with AI assistance from the search and certificate files, and this 4 December 2026 update was prepared the same way. A reviewer should not treat the presence of AI assistance as evidence for or against correctness; the check is the arithmetic and the payload.

### 6.8 Other residual issues

- Sweeps for n \(\ge\) 65 hit the 40-minute budget while still improving, so even the float thresholds there may not be locally optimised.
- The n = 80 printed runtime 512613 s is a timer quirk and should not be treated as a precise wall-clock measurement (Section 2.2).
- Relative to its enclosure width, the n = 80 positivity margin is thinner than the n = 52 margin (Section 6.1 and 6.4).
- `coh_info.py` at large n has condition numbers of about 5 to 6 in the Fibonacci basis (see Appendix C). That is far healthier than the equatorial DFT warning in the deposit, but it is still a float evaluator.
- Two n = 45 polishes exist and must not be confused (Section 2.2).

---

## 7. Ready-to-paste reviewer prompt

A reviewer, including an AI model such as GPT-5.2 Astra, may paste the following prompt together with this entire document.

```
You are auditing a claimed improvement of a certified lower bound on Open Quantum Problem C11 (quantum capacity threshold of the qubit depolarizing channel). The authors explicitly do not claim to have solved C11 or to have found the exact threshold. They claim a candidate-specific exact-arithmetic certificate of positive coherent information for one 80-qubit rank-2 symmetric input at per-Pauli p = 32739/500000 = 0.065478 (q = 3p = 0.196434), improving on this author's earlier certified n = 52 point p = 2609/40000 = 0.065225 (q = 0.195675) and on the previously published certified point p = 32483/500000 = 0.064966 (q = 0.194898).

Please do the following, and report mistakes, gaps, hidden assumptions, and overclaims even if they are small.

1. Check the problem statement, the p versus q convention, the LSD implication "positive one-shot I_c on n copies => Q > 0 at that noise rate", and the divisibility / monotonicity argument used to extend positivity to all smaller p. Flag anything that is stated as fact but is only heuristic.

2. Check every numerical value you can against the tables, terminal lines, certificate fields, and file hashes in the document. Look for transcription errors, p/q mix-ups, and any place a float threshold is treated as if it were certified.

3. Inspect the description of the certifier, especially the ALLOWED_N policy constant originally equal to range(24, 46), the certify.py patch that sets ALLOWED_N = range(3, 81), and the leftover family_id "full-symmetric-rank-two-n24-45-v1" on the n = 52 and n = 80 certificates. Give your best assessment of whether that patch is merely administrative or whether it threatens soundness at n = 52 and, more sharply, at n = 80. State your confidence honestly.

4. Check the state convention (two unnormalised Dicke rows, joint-trace normalisation, not necessarily equal-weight) and the Schur-Weyl reduction, at the level of internal consistency with the cited code.

5. If you can run Python, re-run the published certifier on n80_best.c128 at p = 0.065478, and if possible also on n52_best.c128 at p = 0.065225, and compare classification, enclosure, and payload SHA-256 with the document. If you cannot run it, say so, and list the checks you were able to do instead (including the payload hash and the I_c lower endpoint being strictly positive).

6. End with a verdict in one of these forms, with a short justification:
   - the n = 80 certified-positive claim appears sound, subject to named residual risks;
   - the claim is plausible but you found gaps that must be closed before it is believed;
   - you found a concrete error or overclaim that undermines the result.
Do not compliment the authors. Do not restate their claim as a solution of C11.
```

---

## 8. Appendix

### Appendix A. Full source of the search scripts

These are the exact files used in the sweep, with SHA-256 computed while writing this document. They are search and float-evaluation tools only. They are not the certifier.

#### A.1 `fastci.py`

SHA-256: `2a5fbba707a0885d49bcfb7ea439f6e92f6ac0e7717696918491ae0195a2d782`

```python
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
```

#### A.2 `c11lib.py`

SHA-256: `29f342ffe8d972d18410856b65dc111aeebbca68fc267cce7e40ab6e4e116f02`

```python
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
```

#### A.3 `sweep_n.py`

SHA-256: `6619abe82ca0b3f795c8b7810a5222322ee4306805705950f924b3eebee75f5e`

```python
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
```

### Appendix B. File hashes

Computed from the files on disk while writing this document. The n = 80 certificate hashes below were added on 4 December 2026.

```
e5a680c41c5cebe4d4052c1ed01a41c3147a5be5d084ab5fd89f88526386c877  n52_best.c128
        (identical in the staging folder and in results/)
282657e3606817b170f04a444721acf09509bd9a8f1eb599aaa453bc56c04510  n52_best.json
cff4d52bf0954ac315c2a9512b64180617835ac213b2ec92f5fa9877f7fdf335  cert-n52-p065225.json
1e56f9022fa1c1a8952c05b505853a3be86c0bd126a438fe60bed8e9e43404aa  results/n45_best.c128
        (box polish of EVO1; NOT the laptop payload EVO1-lbfgs-probe.c128)
97cd9dc3e67ac3fca40855a9acd99564b5db9bbf06069c4dd0da79215ab12227  n80_best.c128
        (identical to BEST_n80_p0.065481.c128 and to results/n80_best.c128)
f351ec1c3b258bf3dcd81d742a1aeaac22732317bb0d6960dd87a960fb4d46f9  n80_best.json
30c5459407cd30b5cd777a13d26359774e61de8d4754b0c916cf266581f507a4  cert-n80-p065478.json
        (LF repository copy; the laptop CRLF original hashed to
         d7996d7014e09e8e64bf140672dc889530726576adf5d9b20df36d118c17a1cb)
7f11f2f1f58ccc2191be5dd4475d635238e65e0d4c6977002d2bd79a4867c5ae  payloads/EVO1.c128
8deb4ef55977ac95e902748e87d945ab264dfcc9f35931bc115307e3a8a08a99  exact/certify.py
ce75b1df1b327726e58a92b8926c9843cd9e668176340799a905ec5c3cd1ae34  exact/depolarizing_capacity_rank_two_v1.py
6c606376403982ced18799611fb602f5aae8dcb8c211444e78a99f13c264581a  exact/physics_proof_harness/depolarizing_capacity.py
3edeb44e06540a147d51863185588b9a2318705faa52058a2c31eda72d998400  evaluator/coh_info.py
2a5fbba707a0885d49bcfb7ea439f6e92f6ac0e7717696918491ae0195a2d782  fastci.py
29f342ffe8d972d18410856b65dc111aeebbca68fc267cce7e40ab6e4e116f02  c11lib.py
6619abe82ca0b3f795c8b7810a5222322ee4306805705950f924b3eebee75f5e  sweep_n.py
f20a92045df08c3e28ebb4d3f0f87496cbbc62001a6728d38d39c76bbab0eaf7  seeds.py
dc9c0855c53059d9f134b4544cda5cb611925995f7c79c15a3955a3b23b86f3b  validate.py
b0fb6c96c0a511b28f30f60da7cec44079bfc7aea223c60b1061304e621353d5  crosscheck.py
dfdda946d938ff5e01cf0b34b1b56f3b8eab38078787f681837e12769cedb58e  final_check.py
e800d59018c52600543c7855a263a76ce1a132508c666284d9f0af8f1db10f71  n45.py
eae957c02dd960b5759eb3610d45931fdb2483ac4eb2ff586cf896ec1218461d  results/summary.json
```

The laptop payload `EVO1-lbfgs-probe.c128` and its certificate JSON were not present, so they have no hash here. Only the certifier prefix `2adfadeca8ca23fc` is known.

### Appendix C. Full float sweep table

Source: `results/summary.json`. Record used for the "gain" columns in that file is the laptop n = 45 certified point p = 0.064973. The n = 45 box polish has a negative gain at p_safe, as explained in Section 2.2. All I_c values are float64, at the listed p_safe, in bits.

| n | p_float_threshold | q_float_threshold | p_safe | q_safe | I_c fastci | I_c fib 0.0 | I_c fib 0.371 | basis diff | trace-1 (two bases) | herm | min eig | cond | gain p vs 0.064973 | beats 0.064973 at p_safe? | sha256 of .c128 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 45 | 0.064974462 | 0.194923387 | 0.064972 | 0.194916 | 4.0928526039862466e-08 | 4.0928532057225180e-08 | 4.0928533175701694e-08 | 1.1184765136632024e-15 | -3.4416913763379853e-15, -6.6613381477509392e-16 | 7.6439737329822041e-20 | -9.6532464752949312e-20 | 4.917184475212, 4.917184475212 | -1e-06 | False | `1e56f9022fa1c1a8952c05b505853a3be86c0bd126a438fe60bed8e9e43404aa` |
| 48 | 0.065009998 | 0.195029993 | 0.065009 | 0.195027 | 4.4688970049280570e-08 | 4.4688975703706607e-08 | 4.4688968863068525e-08 | 6.8406380820257295e-15 | 1.5543122344752192e-15, -3.3306690738754696e-16 | 6.1039288804197680e-20 | 0.0000000000000000e+00 | 5.034913658470, 5.034913658470 | 3.6e-05 | True | `18dcf93d047d9f99ad2e4a3ecb435767d42e4a4f5a53ad6813e3604b17ba779c` |
| 52 | 0.065231489 | 0.195694468 | 0.065225 | 0.195675 | 3.1634699212214389e-08 | 3.1634697415974298e-08 | 3.1634698789084162e-08 | 1.3731098642008957e-15 | -4.1078251911130792e-15, -1.4432899320127035e-15 | 2.2728278990911314e-20 | -4.7538966166803936e-20 | 5.043552346969, 5.043552346969 | 0.000252 | True | `e5a680c41c5cebe4d4052c1ed01a41c3147a5be5d084ab5fd89f88526386c877` |
| 56 | 0.065306311 | 0.195918932 | 0.065299 | 0.195897 | 3.4216095344314731e-08 | 3.4216105755752340e-08 | 3.4216098353739784e-08 | 7.4020125559503061e-15 | -2.5535129566378600e-15, -1.9984014443252818e-15 | 1.2705494208814505e-20 | -1.9412964053608287e-20 | 5.364478605537, 5.364478605537 | 0.000326 | True | `cced5e9cb7fbd28ad057cabd945165191b42e771c07bd1fb88c021b430dce204` |
| 60 | 0.065365886 | 0.196097658 | 0.065358 | 0.196074 | 3.3164939411696059e-08 | 3.3164937987793441e-08 | 3.3164936622333555e-08 | 1.3654598861377685e-15 | -4.9960036108132044e-15, -2.3314683517128287e-15 | 1.0722580678219335e-20 | -1.0441398586929190e-20 | 5.431775344616, 5.431775344616 | 0.000385 | True | `a1d223303bbbfb3600f9ddc3876f5c5f3becf36e6cd7ebe467ac6e463fa9492e` |
| 65 | 0.065422432 | 0.196267295 | 0.065415 | 0.196245 | 3.3543789778978192e-08 | 3.3543798531069787e-08 | 3.3543797095631850e-08 | 1.4354379365916561e-15 | 3.1086244689504383e-15, 6.6613381477509392e-16 | 3.3077694008875786e-21 | 0.0000000000000000e+00 | 5.561344717970, 5.561344717970 | 0.000442 | True | `641ddf4322aab3c5c7375a4bcdfef5180912ce9cabe85ccb08105ea5860901d0` |
| 70 | 0.065456224 | 0.196368672 | 0.065450 | 0.19635 | 3.0278241722282890e-08 | 3.0278253204770790e-08 | 3.0278234971229977e-08 | 1.8233540813138291e-14 | -7.8825834748386114e-15, -1.3322676295501878e-15 | 1.2749534182144803e-21 | -7.1323452395873163e-21 | 5.690072170197, 5.690072170197 | 0.000477 | True | `2889b7dacb0dd1dde21efc4777509a84cc2417f0a009c1de6c5fe30de48d0b83` |
| 75 | 0.065468056 | 0.196404169 | 0.065462 | 0.196386 | 3.4553847529417225e-08 | 3.4553849309384542e-08 | 3.4553846405959734e-08 | 2.9034248082474533e-15 | -3.5527136788005009e-15, -7.4384942649885488e-15 | 8.7310157747692822e-22 | 0.0000000000000000e+00 | 5.989108048297, 5.989108048297 | 0.000489 | True | `0fc16b66d9601157f15f386aa551f934155bf24b2ee093ce051e720b0dfe6e29` |
| 80 | 0.065485873 | 0.196457620 | 0.065481 | 0.196443 | 3.0380793307216153e-08 | 3.0380805771303431e-08 | 3.0380801209655350e-08 | 4.5616480800765146e-15 | -4.2188474935755949e-15, 1.3322676295501878e-15 | 4.2434284802001673e-22 | 0.0000000000000000e+00 | 6.279937874199, 6.279937874199 | 0.000508 | True | `97cd9dc3e67ac3fca40855a9acd99564b5db9bbf06069c4dd0da79215ab12227` |

Notes attached to that file, quoted in substance: the table is float64 only; enclosure width was extrapolated to about 2.6e-8 at n = 80, which is why certification of the n = 80 state was run at p = 0.065478; sweeps hit a 40-minute budget and n >= 65 was still climbing. The n = 80 certificate later returned an enclosure width of about 3.30e-8 and a certified-positive classification.

Method string from the same file: "fastci.py polynomial kernel (positive coefficients, sparse k-l=x-y) + scipy L-BFGS-B; seeds lifted by zero-padding low Dicke indices (pad_low); float thresholds by secant; p_safe = largest 6-dp p with float I_c >= 3e-8 bits".

### Appendix D. Facts that could not be confirmed from files, or that a reviewer should treat carefully

These are repeated from the body for convenience.

1. The laptop n = 45 payload `EVO1-lbfgs-probe.c128` and its certificate JSON are not on the disk used for this document. Only the terminal line and the hash prefix `2adfadeca8ca23fc` are known.
2. The original `validate.py` run transcript was not saved. The n = 3, n = 8, and EVO1-fastci numbers in Section 4.2 were obtained by re-running the same script while writing this document. The two-basis EVO1 cross-check was already saved.
3. The float I_c about 4.9e-8 at p = 0.065478 for the n = 80 state is taken from a caveat string in `summary.json` and was not recomputed here.
4. The n = 80 exact certification finished on 4 December 2026 and printed `certified-positive`. This update checked the certificate JSON and payload hash against that terminal line; the certifier itself was not re-run here. The printed runtime 512613 s is a timer quirk (Section 2.2).
5. The n = 52 certifier was not re-run while writing this document, and neither the n = 52 nor the n = 80 certifier was re-run for the 4 December 2026 update.
6. Soundness of the published certifier at n > 45 was not independently proved. The `ALLOWED_N` widening is the central residual risk, and it is more material at n = 80 than at n = 52.
7. The divisibility / monotonicity argument was not re-proved in this document.
8. This work is unrefereed.

---

*End of verification document.*
