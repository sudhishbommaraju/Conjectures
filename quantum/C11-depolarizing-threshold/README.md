# C11: qubit depolarizing channel quantum capacity threshold

This folder records a candidate-specific certified lower bound on Open Quantum Problem C11, the threshold at which the quantum capacity of the qubit depolarizing channel becomes positive. The problem is not solved here. What is claimed is a new exact-arithmetic certificate that coherent information is positive at a higher noise rate than the previously published certified record.

## Claim

There is an explicit 52-qubit, rank-2, permutation-symmetric (Dicke basis) input state with positive coherent information on 52 uses of the qubit depolarizing channel at per-Pauli noise p = 2609/40000 = 0.065225 (q = 3p = 0.195675).

The unchanged exact certifier from the C11-EVO1 deposit printed:

```
n=52 p=0.065225 (2609/40000): certified-positive  I_c in [0.0000000265328328582185, 0.0000000332576243421453]  payload sha256 e5a680c41c5cebe4  8650s
```

The evaluation JSON in this folder, `cert-n52-p065225.json`, records the same classification and enclosure (lower 0.0000000265328328582185..., upper 0.0000000332576243421453...). The payload SHA-256 of `n52_best.c128` is

```
e5a680c41c5cebe4d4052c1ed01a41c3147a5be5d084ab5fd89f88526386c877
```

which matches both the certifier's 16-character prefix `e5a680c41c5cebe4` and the `coefficient_payload_sha256` field in the certificate.

By the LSD theorem plus monotonicity for a fixed input, Q(D_p) > 0 for all p <= 2609/40000.

## Claim boundary

This is a candidate-specific certified lower bound only. It is not a determination of the exact threshold, and the problem is not solved. The known upper bound remains q <= 0.25. The result is unrefereed.

## Record ladder

| Source | Certified (or published) p | q = 3p |
| --- | --- | --- |
| DiVincenzo, Shor, and Smolin (1998) | 0.06352 | 0.19056 |
| Smith and Smolin (2007) | 0.063626 | 0.190878 |
| Fern and Whaley (2008) | 0.0637675 | 0.1913025 |
| Krohn-Grimberghe, arXiv:2608.15870 | 0.064956 | 0.194868 |
| EVO1 deposit, [Zenodo 10.5281/zenodo.23484691](https://zenodo.org/records/23484691) | 0.064966 | 0.194898 |
| This author's earlier n = 45 certificate (payload sha prefix 2adfadeca8ca23fc) | 0.064973 | 0.194919 |
| This n = 52 certificate | 0.065225 (2609/40000) | 0.195675 |

## Conventions

The qubit depolarizing channel is

D_p(rho) = (1-3p) rho + p (X rho X + Y rho Y + Z rho Z),

where p is the probability of each non-identity Pauli. The complementary convention is q = 3p.

The state payload `n52_best.c128` is a little-endian complex128 array of shape (2, 53): two unnormalised rows in the Dicke basis. The companion file `n52_best.json` stores the same amplitudes in text form, together with the float64 threshold found during search (p_float_threshold = 0.06523148718498004). Certification was run at the slightly lower exact value p = 2609/40000 = 0.065225.

## Reproduce

1. Download the C11-EVO1 deposit from Zenodo: https://zenodo.org/records/23484691
2. From the deposit's `exact/` folder, run:

```
python -u certify.py <path>/n52_best.c128 0.065225 out.json
```

The laptop run that produced `cert-n52-p065225.json` took 8650 seconds (about 2.4 hours) on one core and printed `certified-positive`.

## How this state was found

The search was seeded from a 48-qubit state built by lifting an L-BFGS-polished 45-qubit state (zero-padding the low Dicke amplitudes). It was then optimized with L-BFGS using a fast exact-gradient float64 evaluator (the optional `search/` scripts in this folder). The float64 coherent information was cross-checked with the deposit's untouched `coh_info.py` in two Fibonacci-sphere bases, with agreement around 1e-15. The state was then certified with the unchanged exact certifier from the deposit.

AI tools helped write the search code and optimize the state. Certification uses the unchanged published certifier.

## Credits and licence

The exact certifier is by Artus Krohn-Grimberghe (arXiv:2608.15870), licensed CC BY 4.0, and is used here as published in the EVO1 deposit (Zenodo 10.5281/zenodo.23484691). The problem statement is Open Quantum Problems entry C11: https://openquantumproblems.com/p/C11

This folder is licensed CC BY 4.0.
