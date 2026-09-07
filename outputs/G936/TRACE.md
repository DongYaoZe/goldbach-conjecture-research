# G936 TRACE — literature raid for M2 fourth moments / cross-level Kloosterman covariance

Date: 2026-09-01

## Scope and chronology

- Read `tasks/G936.md` and `00_RESEARCH_PROTOCOL.md` first.
- Fixed one adversarial sufficiently large even target `N` throughout the theorem-facing comparison. No target average was used positively.
- No Lean/lake. No push.
- Wrote only under `outputs/G936`.
- Physical Möbius/kappa/root-number/localizer signs were not manipulated anew in this literature task. Exact sign chronology is inherited from frozen G789/G824/G844/G868/G871/G872/G876/G878. In particular the cross-level `mu(d)` is only discussed while it is still linear; no sign is reused after positivity.

## Frozen project inputs checked

Current SHA-256 values were computed and matched the declared `RESULT.sha256` for:

- G789: `989979bd465d70243257d2192cb3ddeff76c00affc8aaf83bb5ec9eef071154c`
- G824: `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`
- G844: `1cdc60f71bf29d5738e612eb835fc4e650d6fc8597fd3c936c143f633eec4f94`
- G868: `215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a`
- G871: `ae8f22996dfd319eecba0112e9af8375a708650240287583456b1856e283025b`
- G872: `b72d161ab844a16c0d30c5838055d181b6ffc6b73acbba1b974926d2b5a24876`
- G876: `6de4852db7daf0ea3e2519cde09753e83959f19c4136c2d9d0b5ddf862c7a45c`
- G878: `4e578f8c328948d680f18ee08266aef2ab5ae68c5f1651456721a4b5070704f1`

G932 had `RESULT.md`/`TRACE.md` but no final hash at the comparison gate. It was read only as **provisional sibling consistency evidence**, never promoted to a frozen theorem. Its thin-shift observation was independently compatible with the exact G878 shifted-product geometry and is labeled provisional in RESULT.

## Exact M2 theorem-facing state recovered

From frozen G871/G878:

`V_d = phi(d)^(-1) sum_{chi != chi0 mod d} |P_1(chi) P_2(chi)|^2`, with `P_i(chi)=sum_{p~P} b_i(p)chi(p)`, `P^2=dH`, `P=d^beta`, `4/7<beta<7/12`, `H=d^(2beta-1)`.

Same-weight fourth moment target:

`M4^o(d;b)=phi(d)^(-1) sum_{chi != chi0}|sum_p b(p)chi(p)|^4`.

Exact lower floor gives diagonal scale `P^2/log^2 P`; hence the natural fixed-log target has `0<B<=2`.

Equivalent shifted-product state:

`V_d=sum_{|k|<<H} E_k - |T_12|^2/phi(d)`, with `p1 p2-q1 q2=kd`.

From frozen G872/G876, `v=1` gives `r=d` and physical coefficient exactly `mu(d)`. A positive Hilbert direct sum across levels is sign-blind; a useful cross-level theorem must generate nonzero `d1 != d2` coupling before positivity.

From frozen G844, exact centered Kloosterman completion exposes full additive Fourier vectors in both prime variables. Prime support does not imply `P`-length Fourier support.

## Primary/current source audit

### Milićević–Qin–Wu, arXiv:2511.07550v1

Current arXiv record checked on 2026-09-01: submitted 10 Nov 2025; only v1 listed; 37 pages.

Primary PDF inspected directly, including a rendered screenshot of page 2 containing Theorem 1.1. The theorem treats normalized Kloosterman sums with conditions

`1 <= M <= N q^(1/4)`, `M^(7/5)N < q^(3/2)`, `MN <= q^(5/4)`

and relative factor

`M^(-1/2)q^(1/6) + M^(-3/25)N^(-3/10)q^(1/5) + (MN)^(-3/16)q^(11/64)`.

For `M=N=P=d^beta`, all theorem hypotheses hold on M2 because the restrictive conditions reduce to `beta<5/8`.

Exact rational audit:

- savings branches: `beta/2-1/6`, `21beta/50-1/5`, `3beta/8-11/64`;
- bottleneck on M2 is `delta_MQW=21beta/50-1/5`;
- endpoint savings: `1/25` at `beta=4/7`, `9/200` at `beta=7/12`.

Exact G844 full-Fourier block restoration has `R=d/P=d^(1-beta)` blocks per variable after positive Cauchy. Net excess exponent:

`1-beta-delta_MQW = 6/5 - 71beta/50`.

Endpoints:

- `68/175 = 0.388571...`;
- `223/600 = 0.371666...`.

Therefore MQW is a new close **local** M2 match but cannot be positively restored to the exact full vector. Modulus-by-modulus use also spends `mu(d)`.

### Blomer–Pascadi, arXiv:2607.24311v1

Current arXiv record checked: submitted 27 Jul 2026; still v1 as of 2026-09-01. Abstract states all-modulus bilinear Kloosterman bounds and `c^(-1/32)` saving at square-root length.

Frozen G844 had directly audited the primary current TeX and proved the exact full-Fourier restoration deficit at `P=d^beta` is `d^(11/18-beta/3)`, endpoints `d^(53/126)` and `d^(5/12)`. G936 did not re-promote any stronger claim.

### Pascadi, arXiv:2511.08445v2 / GAFA 2026

Important status correction during G936: an older cached source was v1, but current arXiv says last revised 21 Jun 2026, v2, “Various revisions and minor corrections following referees' comments.” Springer primary record says published online 21 Aug 2026, DOI `10.1007/s00039-026-00746-0`.

Current theorem architecture remains fixed-modulus bilinear Kloosterman / positive large-sieve use; no prime-Fourier compression or signed cross-level covariance statement located.

### Hu–Petrow–Young generalized PBK

Current Cambridge/UCL primary record checked: Forum of Mathematics, Sigma 14 (2026), e27, published online 24 Feb 2026, DOI `10.1017/fms.2026.10176`.

Accepted primary TeX inspected locally from `outputs/G931/sources/hpy/GeneralizedPBKFforApplications_final.tex`.

Relevant facts read directly:

- generalized PBK for specified nonarchimedean local components;
- local newform projector framework;
- explicit local supercuspidal/principal-series families;
- optimal large sieve theorem for a finite automorphic family whose members have the same finite conductor `q`:
  `sum_pi |sum_{n<=X} a_n lambda_pi(n)|^2 << (|F|+X)(XqT)^eps sum |a_n|^2` under TF/NmL/FTB/CvF.

This is a positive fixed-family spectral theorem, not a moving-level physical `mu(d)` covariance. No positive numerical M2 estimate was imported from it.

### Humphries–Yang, arXiv:2606.11451v1

Current arXiv/title record checked: submitted 9 Jun 2026, v1. Primary TeX inspected from `outputs/G931/sources/hy/GL_2x_GL_2.tex`.

Read directly:

- explicit Rankin–Selberg subconvexity Theorem A;
- regularized spectral reciprocity theorem;
- detailed conductor and local test-vector analysis.

The theorem family concerns automorphic `L`-value moments / specified input automorphic data, not arbitrary modulus-dependent centered semiprime Fourier vectors with an external rough-level `mu(d)` weight. Architecture comparison only.

### Matomäki–Teräväinen

Current arXiv record checked: arXiv:2301.07679v3, last revised 15 Feb 2024; referee comments incorporated; related journal DOI shown. Frozen G878 primary audit gives relevant transference threshold `N >= q^(2/3+kappa)`, above M2 `beta<7/12`.

### Evans

Current Cambridge primary article inspected. Theorem 1.1 is an almost-all additive-shift asymptotic for restricted two-almost-prime correlations, with `log^(19+eps) X <= H <= X log^(-A)X`. This does not control the sparse progression `h=kd` because an exceptional set negligible among all `O(P^2)` shifts can contain all `O(H)` multiples of `d`.

### Korolev prime Kloosterman

Current arXiv abstract checked: nontrivial prime reciprocal/Kloosterman estimate begins at `X >= q^(3/4+eps)`, far longer than M2 `P<d^(7/12)`.

### Wright I / II

Current arXiv records rechecked:

- `2604.25177v2`, revised 7 Aug 2026;
- `2608.27732v1`, submitted 27 Aug 2026.

Frozen G824 already performs their exact physical attachment audit and finds the literal top shell remains power-supercritical. Comparison only.

## Web search coverage

Queries included combinations of:

- fixed modulus character fourth moments over primes;
- products of primes / multiplicative energy modulo `q`;
- prime Kloosterman sums;
- 2025–2026 bilinear Kloosterman forms;
- varying-level Kuznetsov/PBK;
- spectral reciprocity with conductor/local test-vector control;
- recent fourth moments of Dirichlet `L`-functions.

No current primary theorem located gives the literal fixed-`d` prime fourth moment or the literal signed rough-level covariance.

## No-positive-import rule in G936

No external analytic theorem is used positively to claim a new M2 saving. External theorems are used only for current-range/interface comparison. The new rigorous content of G936 is the exact rational range/restoration calculation for MQW **conditional only on attaching it to one local `P x P` Kloosterman block**, followed by the frozen G844 exact proof that such blocks cannot be positively restored at acceptable cost.

## Files / diagnostics

Created only:

- `outputs/G936/RESULT.md`
- `outputs/G936/TRACE.md`
- `outputs/G936/CHECKER.py`
- `outputs/G936/checker.txt` (after execution)
- `outputs/G936/RESULT.sha256` (after freeze)

`CHECKER.py` uses exact `fractions.Fraction` arithmetic to verify:

- MQW endpoint savings `1/25`, `9/200`;
- MQW full-frequency restoration excess `68/175`, `223/600`;
- frozen G844 BP deficits `53/126`, `5/12`;
- M2 `H` exponents `1/7`, `1/6`.

Completion audit passed: `CHECKER.py` printed `ALL G936 EXACT EXPONENT CHECKS PASS`; scope inspection showed the only files created by this child are under `outputs/G936`; `git diff --check` reported no tracked whitespace error; `secret_scan` on `outputs/G936/**` returned no findings; `RESULT.md` was frozen read-only; SHA-256 was written and immediately reverified as `c7aca191228a46b89a22679532afc7750b96410a6326fdfdaf7423fc4422d5c3`. The durable logical session was then marked completed.

## Final status

No source-legal black-box closure was found. The sharp successor targets are:

1. fixed-squarefree-modulus prime ACZ fourth moment at `P^2 L^{-B}`, `0<B<=2`;
2. signed rough-level relative trace with genuine off-diagonal level coupling before positivity;
3. prime-Fourier compression with `d^{o(1)}` total restoration cost, enabling MQW/BP attachment.

M2 remains OPEN. Binary Goldbach remains OPEN.
