# G932 TRACE

Date: 2026-09-01
Logical session: `s_d2fe3d92d1eee6c3ce81420d`

## T1 — assignment and protocol

Read `tasks/G932.md` and `00_RESEARCH_PROTOCOL.md`. Scope: fixed adversarial sufficiently large even `N`; no target averaging as positive evidence; no Lean/lake; no push; child writes only under `outputs/G932`; preserve physical sign chronology; return a sharp obstruction if the requested `B>0` theorem cannot be established.

## T2 — dependency gate

Read and hash-validated frozen G828/G871/G878.

- G828 actual/recorded SHA-256: `b0d6fe8a3d7028510e50b5d7b4147b1ea2d889d74777ba45e14bcc0328d6dba9`; read-only.
- G871 actual/recorded SHA-256: `ae8f22996dfd319eecba0112e9af8375a708650240287583456b1856e283025b`; read-only.
- G878 actual/recorded SHA-256: `4e578f8c328948d680f18ee08266aef2ab5ae68c5f1651456721a4b5070704f1`; read-only.

G931 has no result and is not used.

## T3 — inherited exact target

Recorded the frozen identities

`V_d = E_d - |T12|^2/phi(d)`

and

`E_d = sum_{|k|<<H} E_k`, where `E_k` is the weighted four-prime equality `p1 p2 - q1 q2 = k d`.

Hard scale: `P^2=dH`, `P=d^(beta+o(1))`, `4/7<beta<7/12`, so `H/P=P/d=o(1)`.

G871/G878 already certify that `E_0` is the direct/swapped prime-factorization diagonal of size at most diagonal scale and that the nonzero shifts must reconstruct the principal term before centering.

## T4 — new thin-shift lemma

Fix `p1,p2,q1`. Since `(d,q1)=1`, any solution of

`p1 p2 - q1 q2 = k d`

satisfies

`k = p1 p2 d^{-1} (mod q1)`.

The physical k-support has `K=O(H)`, while `q1~P` and `K/P=O(P/d)=o(1)`. Hence for sufficiently large hard cells `2K+1<q1`, so at most one integer in the whole physical k-window lies in the required residue class.

This proves the one-nonzero-k-per-triple lemma exactly.

## T5 — exact triangular rewrite

Defined the unique short representative `kappa_d(p1,p2;q1)` when it exists, and

`Q_d=(p1 p2-kappa_d d)/q1`.

Then the aggregate nonzero shift sum is exactly a three-prime sum with:

1. a short-residue membership condition on `kappa_d`, and
2. a primality/physical-support test on the uniquely determined `Q_d`.

No sign or average is introduced by this rewrite.

## T6 — scale audit

For prime-indicator normalization, inherited frozen scale gives principal nonzero-shift mass

`P^2 H / log^4 P`.

Desired centered error is `P^2 log^{-B}P`, hence required relative precision is

`log^(4-B) P / H`.

Because H is a fixed power `d^(1/7..1/6+o(1))`, even any fixed logarithmic relative saving `log^{-A}P` is insufficient. This is an exact scale statement, not a heuristic.

## T7 — finite diagnostics

A finite Python diagnostic was run on unweighted prime cells with prime moduli:

- d=1009, primes in [60,100], K=6: centered identity error about `3.2e-12`, `E_0=120`, max nonzero k per triple = 1;
- d=2003, primes in [80,130], K=5: identity error about `5.4e-13`, `E_0=153`, max = 1;
- d=5003, primes in [130,190], K=4: identity error about `1.5e-11`, `E_0=231`, max = 1.

Finite computations are diagnostic only.

## T8 — current source audit

No external theorem is needed positively for the new lemmas.

Current primary/current sources checked for possible direct closure:

1. Natalie Evans, *Correlations of Almost Primes*, Math. Proc. Cambridge Philos. Soc. 174 (2023), 301–344, DOI `10.1017/S0305004122000251`. Cambridge current page checked 2026-09-01. The theorem is almost-all in a dense additive shift interval and for a restricted E2 set. It cannot control the sparse sampled shifts `h=kd` at one fixed d; the permitted exceptional set is much larger than the O(H) sample.

2. Kaisa Matomäki and Joni Teräväinen, *Products of primes in arithmetic progressions*, JRAM 808 (2024), 193–240, arXiv `2301.07679`. Frozen G878 already audited the primary text: the relevant transference proposition starts at prime length `q^(2/3+kappa)`, whereas M2 has exponent below `7/12`. Comparison only.

3. Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, Geom. Funct. Anal., published online 2026-08-21, DOI `10.1007/s00039-026-00746-0`. Springer current primary article checked 2026-09-01, including Theorem 1.1 and Theorem 7.1. It gives strong fixed-modulus Kloosterman bilinear bounds, but the G932 exact triangular kernel has a variable opened-prime modulus plus a fourth-prime condition; retaining fixed d does not automatically preserve the centered principal subtraction. No black-box application was found or claimed.

No correction/withdrawal affecting the cited current records was found in the status checks. Since none of these external results is used positively in the proved G932 lemmas, the mathematical proof does not depend on them.

## T9 — final classification before validation

Proved:
- exact zero-shift diagonal;
- thin-shift rigidity `<=1` nonzero k per opened triple;
- exact triangular sparse-residue/fourth-prime rewrite;
- fixed-power relative-precision requirement.

Not proved:
- the required fixed-d sparse-shift four-prime asymptotic;
- any `V_d << P^2 log^{-B}P` with B>0;
- M2 closure;
- Goldbach.

## T10 — final validation, freeze, and durable completion

Validation after the mathematical result was finalized:

- `python outputs/G932/CHECKER.py`: `ALL_G932_DIAGNOSTICS_PASSED`;
- UTF-8 hygiene: PASS for `RESULT.md`, `TRACE.md`, `CHECKER.py`; no NUL bytes;
- scoped `git diff --check -- outputs/G932 tasks/G932.md`: clean;
- Local Shell `secret_scan` on `outputs/G932/**`: no findings;
- current primary-source status rechecked on 2026-09-01 for Evans (Cambridge), Matomäki–Teräväinen (arXiv primary HTML), and Pascadi (Springer); the range statements recorded above remain consistent with the current source pages.

Frozen `RESULT.md` SHA-256:

`fe509b690f41372e258d488ffdfedc253c092a395228d280f2f32f15f9efa507`

`RESULT.sha256` records the same digest, `RESULT.md` is read-only, and a post-freeze rehash matched exactly.

The registered durable child `goldbach-g932-260901` was bound to logical session `s_d2fe3d92d1eee6c3ce81420d` and `child-complete` succeeded:

- durable task status: `completed`;
- completion ref: `sha256:fe509b690f41372e258d488ffdfedc253c092a395228d280f2f32f15f9efa507`;
- generation: `0`;
- protocol revision: `1`;
- legacy task state: `COMPLETED`.

`RESULT.md` was not modified after freezing. Goldbach remains OPEN.
