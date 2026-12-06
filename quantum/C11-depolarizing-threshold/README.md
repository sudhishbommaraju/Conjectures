# C11: qubit depolarizing channel quantum capacity threshold

This folder records a candidate-specific certified lower bound on Open Quantum Problem C11, the threshold at which the quantum capacity of the qubit depolarizing channel becomes positive. The problem is not solved here. What is claimed is a new exact-arithmetic certificate that coherent information is positive at a higher noise rate than the previously published certified record.

## Claim

There is an explicit 80-qubit, rank-2, permutation-symmetric (Dicke basis) input state with positive coherent information on 80 uses of the qubit depolarizing channel at per-Pauli noise p = 32739/500000 = 0.065478 (q = 3p = 0.196434).

The unchanged exact certifier from the C11-EVO1 deposit printed:

```
n=80 p=0.065478 (32739/500000): certified-positive  I_c in [0.0000000233112665052740, 0.0000000562771317993376]  payload sha256 97cd9dc3e67ac3fc  512613s
```

The evaluation JSON in this folder, `cert-n80-p065478.json`, records the same classification and enclosure (lower 0.0000000233112665052740..., upper 0.0000000562771317993376...). The payload SHA-256 of `n80_best.c128` is

```
97cd9dc3e67ac3fca40855a9acd99564b5db9bbf06069c4dd0da79215ab12227
```

which matches both the certifier's 16-character prefix `97cd9dc3e67ac3fc` and the `coefficient_payload_sha256` field in the certificate. The original search filename `BEST_n80_p0.065481.c128` is also included and is byte-identical to `n80_best.c128`.

By the LSD theorem plus monotonicity for a fixed input, Q(D_p) > 0 for all p <= 32739/500000.

An earlier certificate in this folder, `cert-n52-p065225.json`, established the previous bound in this series at n = 52, p = 2609/40000 = 0.065225 (q = 0.195675).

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
| This author's earlier n = 52 certificate | 0.065225 (2609/40000) | 0.195675 |
| This n = 80 certificate | 0.065478 (32739/500000) | 0.196434 |

## Conventions

The qubit depolarizing channel is

D_p(rho) = (1-3p) rho + p (X rho X + Y rho Y + Z rho Z),

where p is the probability of each non-identity Pauli. The complementary convention is q = 3p.

The state payload `n80_best.c128` is a little-endian complex128 array of shape (2, 81): two unnormalised rows in the Dicke basis. The companion file `n80_best.json` stores the same amplitudes in text form, together with the float64 threshold found during search (p_float_threshold = 0.06548587528618427). Certification was run at the slightly lower exact value p = 32739/500000 = 0.065478.

The earlier payload `n52_best.c128` is the same format with shape (2, 53). Its companion `n52_best.json` records p_float_threshold = 0.06523148718498004. Certification of that state was run at p = 2609/40000 = 0.065225.

## Reproduce

1. Download the C11-EVO1 deposit from Zenodo: https://zenodo.org/records/23484691
2. From the deposit's `exact/` folder, run:

```
python -u certify.py <path>/n80_best.c128 0.065478 out.json
```

The laptop run that produced `cert-n80-p065478.json` printed `certified-positive` and a runtime of 512613 seconds (about 142 hours). That printed duration is longer than the wall-clock span of the successful run (started the night of 1 December 2026 and finished on 4 December 2026), so it should be treated as a timer quirk, not a precise wall-clock measurement.

To reproduce the earlier n = 52 certificate instead:

```
python -u certify.py <path>/n52_best.c128 0.065225 out.json
```

That laptop run took 8650 seconds (about 2.4 hours) on one core and also printed `certified-positive`.

## How this state was found

The search was seeded from a 48-qubit state built by lifting an L-BFGS-polished 45-qubit state (zero-padding the low Dicke amplitudes). It was then optimized with L-BFGS using a fast exact-gradient float64 evaluator (the optional `search/` scripts in this folder). The float64 coherent information was cross-checked with the deposit's untouched `coh_info.py` in two Fibonacci-sphere bases, with agreement around 1e-15. The n = 52 and n = 80 states were then certified with the unchanged exact certifier from the deposit. The n = 80 certification used p = 0.065478, slightly below the float search's p_safe = 0.065481, for enclosure headroom.

AI tools helped write the search code and optimize the state. Certification uses the unchanged published certifier.

## Credits and licence

The exact certifier is by Artus Krohn-Grimberghe (arXiv:2608.15870), licensed CC BY 4.0, and is used here as published in the EVO1 deposit (Zenodo 10.5281/zenodo.23484691). The problem statement is Open Quantum Problems entry C11: https://openquantumproblems.com/p/C11

This folder is licensed CC BY 4.0.
