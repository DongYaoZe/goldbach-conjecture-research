# G1047 TRACE — vector-valued semiprime-modulus Korolev audit

Date: 2026-09-03 (+08:00)

Durable child: `goldbach-g1047-260901`

Logical session: `s_92201a17477f41f9e37bb2f7`

## T00 — task, protocol, durable session

Read first:

```text
205eeeef213d42531764031eafc3359f884ce0c926d3f7ece8f97c8194d845dd  tasks/G1047.md
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
```

G1047 has no STRICT BLIND fence. Objective: upgrade frozen G988's scalar arbitrary-composite Korolev reciprocal logarithm to the exact M2 Hilbert/vector packet retaining `h,p1,p2`, legal masks, and the outer signed level before positivity, or return the sharp vector obstruction and weakest sufficient successor theorem.

The durable LSM logical session `s_92201a17477f41f9e37bb2f7` was resumed/taken over and bound to LWS child `goldbach-g1047-260901`. The existing Goal plan has four stages: evidence gate; Korolev/vector audit; theorem-versus-obstruction; write/freeze/validate/complete.

No Lean/lake command and no Git push/reset/rebase/clean is used. Writes are confined to `outputs/G1047`.

## T01 — frozen evidence gate

Frozen/read-only/hash-valid project inputs used positively:

```text
71ee1613382e21f6ed8d342ea3d8e34402b3bea0b084286adc79a6fbed18c537  outputs/G988/RESULT.md
65d2bc0322b2183c2f1270d1f8ef530160fb28a55b24a57277213c174505df87  outputs/G991/RESULT.md
215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a  outputs/G868/RESULT.md
b72d161ab844a16c0d30c5838055d181b6ffc6b73acbba1b974926d2b5a24876  outputs/G872/RESULT.md
a25ffc0d1a14c0b7fc6f1fde9b1b1ad6478fdcded7b4d0eae7f0790112fa2775  outputs/G825/RESULT.md
5083b371379eb495c50f812d4589d5f67a5e1673adb84d090c9aa593aa438c6c  outputs/G795/RESULT.md
```

Inherited facts used:

- G988: for fixed legal generic `(s,h,p1,p2)`, additive reciprocity gives a length `X=Q/s` Möbius reciprocal sum modulo `u=s p1 p2`, and Korolev 2018 Theorem 1 gives `X loglog(u)/log(u)`.
- G825/G868: one physical-prime Cauchy plus complete additive Parseval recovers the entire material `H` power; clean level scale is `P sqrt(Hr)/log P`, and after physical Route125 `+L` the arithmetic core is critical `Q^2` with no spare global negative logarithm.
- G872: after positive direct-sum separation in the level, multiplication by `mu(r)` is a unitary sign gauge and cannot create a saving.
- G991: before level positivity, a global physical-prime Cauchy creates a genuine `(r1,r2)` kernel; complete cross-Parseval is level-diagonal; diagonal and small-lcm pairs are fixed-power small; the remaining hard family is a centered restricted-sampling covariance for distinct levels with lcm above the physical prime square.
- G795: the reciprocal and mask-aware post-Poisson coordinates are exact alternate descriptions of the same physical packet; no second independent oscillation may be credited by switching coordinates.

The fixed target `N` remains one adversarial sufficiently large even integer. No target averaging is introduced.

## T02 — primary Korolev source reread

Primary source inherited/vendored from frozen G988:

```text
7fec569881822e0efc731e2875301e2553e3bf1d7e426c04beb841d78f17a9e5  outputs/G988/sources/korolev_1610.09171.tex
```

Theorem 1 is scalar and fixed-modulus: for multiplicative `|f|<=1`, arbitrary sufficiently large integer `q`, fixed `0<epsilon<1/2`, and `q^(1/2+epsilon) << x <= q`, it gives

`|S_q(x;f)| <= 562 x loglog(q)/(epsilon log(q))`.

The G988 M2 specialization with `epsilon=1/4` remains legal. At the hostile endpoint `beta=7/12`,

`X/u^(3/4) = Q^(1-3beta/2) s^(-7/4) = Q^(1/8-o(1))`,

so the scalar theorem has ample length margin.

The proof was reread at the decisive Lemma 5 step. After multiplicative decomposition by a prime `p`, Korolev takes an outer absolute value and Cauchy. The resulting off-diagonal correlation is

`sum_{m<=M}' e_q(a1 m* + b1 m)`

at one and the same fixed modulus `q`; it is bounded using his Lemma 3, an incomplete Kloosterman/Weil-Estermann estimate.

This is the exact interface obstruction to a formal M2 Hilbert lift: retaining the physical prime coordinates makes `q=s p1 p2` vary with the vector coordinate, so the Hilbert square couples different moduli. Those correlations are absent from Korolev's scalar proof.

Classification: primary-source proof-interface audit.

## T03 — current source/status check

On 2026-09-03 the live MathNet/Izvestiya record for Korolev's paper was checked again. It still lists:

M. A. Korolev, *Kloosterman sums with multiplicative coefficients*, Izvestiya: Mathematics 82:4 (2018), 647–661, DOI `10.1070/IM8633`, received 24 Nov 2016, revised 20 Mar 2017.

The live record and current arXiv record remain available; the targeted search did not surface a correction/withdrawal notice.

A targeted current search was also run for Hilbert/vector-valued multiplicative Kloosterman estimates, varying/composite-modulus vector large sieves, Möbius reciprocal sums, and recent 2025–2026 related literature. No primary theorem located in that audit had printed hypotheses implying the structured G1047 covariance target below. This is only a bounded search result, not an impossibility theorem about all literature.

No new external theorem is used positively beyond the already source-audited Korolev scalar result.

## T04 — arbitrary Hilbert coefficient extension is false

Tested the overly broad candidate statement

`|| sum_{r~X}' mu(r) g_r e_q(a inv(r)) ||_H << X L^-delta`

uniformly for arbitrary `||g_r||<=1`.

Take one unit vector `e` and choose

`g_r = mu(r) e_q(-a inv(r)) e`.

Then each summand equals `mu(r)^2 e`; on a legal semiprime modulus cell the squarefree numbers coprime to the two large modulus primes have positive density in a dyadic interval, so the norm is `asymp X`, contradicting every fixed negative logarithm.

Therefore no dimension-free arbitrary bounded Hilbert-coefficient version can be the desired theorem. The literal M2 structure must be present in the theorem statement.

Classification: proved elementary obstruction.

## T05 — exact physical Hilbert realization before positivity

On the primitive `v=1` top shell, for fixed legal `s` and `r~X=Q/s`, define

`A_r(x) = sum_h a_r(h) sum_p1 b_{1,r}(p1) e_r(C_r h inv(p1) x)`

and the physical `p2`-vector

`F_r(p2) = rho_r b_{2,r}(p2) A_r(inv(p2))`.

The signed packet is

`T_s = sum_p2 sum_r mu(r) F_r(p2)`.

One global Cauchy only in the same physical `p2` family gives

`|T_s|^2 <= n2 ||sum_r mu(r)F_r||_{l2(p2)}^2`, `n2 << P/log P`.

No level sign has been erased at this stage. Additive reciprocity is an exact coordinate change of each scalar component, so this is simultaneously the pre-reciprocity Parseval realization and the vector version of the G988 reciprocal packet.

Classification: proved exact reduction.

## T06 — exact vector Gram = G991 cross-level kernel

Expanding the vector energy gives

`||sum_r mu(r)F_r||_2^2 = sum_{r1,r2} mu(r1)mu(r2) rho_r1 conj(rho_r2) K(r1,r2)`

with

`K(r1,r2) = sum_p2 b_{2,r1}(p2) conj(b_{2,r2}(p2)) A_r1(inv(p2)) conj(A_r2(inv(p2)))`.

This is exactly the G991 non-diagonal level kernel on the `v=1` face. Thus the M2 “vector Korolev” norm is not merely analogous to the G991 covariance; it is the same quadratic object in reciprocal/pre-reciprocity coordinates.

Classification: proved exact identity.

## T07 — common-lcm notation repair

A first finite diagnostic attempt incorrectly asked for a physical prime inverse modulo the full lcm `M=[r1,r2]`. It failed when a prime was invertible modulo its own level but not the other level. This exposed a notation issue in the naive common-space formula.

The corrected exact pullback is:

- `r1=g a`, `r2=g b`, `M=gab` with `a,b,g` pairwise coprime on squarefree support;
- choose `u1 p1 = 1 mod r1` and `u2 p1' = 1 mod r2` separately;
- lift the two additive characters to modulus `M` by the factors `M/r1=b` and `M/r2=a`.

Complete orthogonality requires

`b h u1 = a h' u2 mod M`.

Modulo `a`, the left side is a unit while the right side vanishes, hence `a=1`; modulo `b`, similarly `b=1`. Therefore `r1=r2`.

So G991's level-diagonal conclusion survives intact, while G1047 records the fully literal formula: use own-level inverses and lift the additive characters by `M/r_i`.

For the physical `p2` sampling kernel, the same `p2` occurs in both factors. Nonzero support therefore imposes `(p2,r1r2)=1`, so its inverse modulo `M` is literal.

Classification: new exact notation/interface repair + independent level-orthogonality proof.

## T08 — hard family and exact logarithmic target

Frozen G991 deletes, relative to the coefficient-blind critical vector energy:

1. the diagonal `r1=r2`, by relative factor `X^-1`;
2. all distinct-level pairs with `[r1,r2] <= P^2 L^C`, by relative factor `P^2/X^2 L^O(1) = Q^(2beta-2+o(1))`, between `Q^-6/7+o(1)` and `Q^-5/6+o(1)`.

Every remaining distinct-level interaction is the centered inverse-prime sampling discrepancy after the complete mean vanishes.

Hence the unique hard vector family is

`r1 != r2`, `[r1,r2] > P^2 L^C`, centered restricted sampling only.

Let

`E_r = sum_{h,p1}|a_r(h)b_{1,r}(p1)|^2`.

The coefficient-blind critical energy is

`Ecrit = X sum_{r~X}|rho_r|^2 r E_r`.

On a normalized clean prime-indicator cell, `E_r << HP/log P`, hence `Ecrit ~ X^3 HP/log P` at the clean ledger scale.

An energy saving `L^-2A` gives after the single physical `p2` Cauchy

`|T_s| << P sqrt(H) X^(3/2)/log P * L^-A = X P sqrt(HX)/log P * L^-A`,

which is exactly the G988/G868 Parseval baseline with the required negative logarithm.

Thus the weakest sufficient theorem is the structured hard covariance estimate written as G1047-SCV in `RESULT.md` equation (10.1): an `L^(-2A-C0)` bound only for distinct levels with lcm above `P^2 L^C`, while retaining the exact physical coefficient/mask family and `mu(r1)mu(r2)` before positivity.

Classification: proved sufficient criterion; analytic estimate remains OPEN.

## T09 — theorem-order conclusion

Three possible orders were audited:

- Scalar Korolev first: obtains `L^-1+o(1)` in `r` for fixed physical coordinates but loses the joint `H` recovery; absolute restoration leaves the polynomial factor `H loglog(Q)/L^2` relative to critical `Q^2` after the physical macroscopic logarithm.
- Parseval first level-by-level: recovers `H`, but G872's direct-sum sign-gauge theorem makes `mu(r)` unusable afterwards.
- One global physical-prime Cauchy before level positivity: preserves `mu(r)` and produces the exact non-diagonal covariance; this is the only legal combined route, but it needs the genuinely new G1047-SCV estimate.

The requested full vector negative logarithm is therefore not proved. The obstruction is no longer “composite modulus” and no longer “recover H”; it is the signed centered cross-level sampling covariance on the low-gcd/super-prime-square-lcm family.

M2 remains OPEN. Binary Goldbach remains OPEN.

## T10 — diagnostics

Created `outputs/G1047/CHECKER.py` (stdlib only). It checks:

- `2 beta-1` ranges from `1/7` to `1/6` on M2;
- hostile Korolev `epsilon=1/4` length margin exponent is `1/8`;
- distinct-level complete cross-Parseval collision absence using the corrected own-level inverse lift;
- exact equality of the signed physical vector norm and expanded cross-level Gram;
- an explicit bounded coefficient cancelling both `mu(r)` and reciprocal phase.

Clean recorded output:

```text
M2 H exponent range: 1/7 to 1/6
Korolev epsilon=1/4 worst length margin exponent: 1/8
Distinct-level complete cross-Parseval collisions absent in 12 level pairs
Signed vector norm = expanded cross-level Gram, error 0.0
Adversarial bounded Hilbert/scalar coefficient removes all phase: mass 12124 out of 20000
G1047 CHECK PASS
```

Finite checks are diagnostics only. The promoted identities/obstructions have direct arguments in `RESULT.md`.

## T11 — files before final freeze

Files created in child scope:

```text
outputs/G1047/RESULT.md
outputs/G1047/TRACE.md
outputs/G1047/CHECKER.py
```

At this stage the current `RESULT.md` hash after the common-lcm sampling wording repair is:

```text
fac37df855404d3a68233f9833ebab204f13620547442042bbdf3d72828e6f92  outputs/G1047/RESULT.md
```

The final completion checks, freeze, SHA sidecar, LWS `child-complete`, and session/Goal finish are recorded below after they are actually executed.

## T12 — pre-freeze acceptance checks

Executed before freezing `RESULT.md`:

- `outputs/G1047/CHECKER.py` -> `G1047 CHECK PASS`;
- UTF-8 replacement/mojibake scan -> PASS;
- trailing-whitespace scan -> PASS;
- `git diff --check -- outputs/G1047` -> no errors;
- `git status --short -- outputs/G1047` -> only the new child directory `?? outputs/G1047/`;
- Local Shell secret scan over `outputs/G1047/**` -> zero findings.

Final pre-freeze `RESULT.md` SHA-256:

```text
fac37df855404d3a68233f9833ebab204f13620547442042bbdf3d72828e6f92  outputs/G1047/RESULT.md
```

The next step writes that exact hash to `RESULT.sha256`, sets `RESULT.md` read-only, verifies the sidecar/hash pair, and durable-completes the child with `sha256:fac37df855404d3a68233f9833ebab204f13620547442042bbdf3d72828e6f92`.

## T13 — freeze and durable completion

`RESULT.sha256` was written as

```text
fac37df855404d3a68233f9833ebab204f13620547442042bbdf3d72828e6f92  RESULT.md
```

and `RESULT.md` was set read-only. Immediate verification returned the same SHA-256 and `readonly=True`.

LWS durable completion then succeeded:

```text
child_task_id: goldbach-g1047-260901
durable_task_status: completed
completion_ref: sha256:fac37df855404d3a68233f9833ebab204f13620547442042bbdf3d72828e6f92
generation: 0
protocol_revision: 1
legacy_task_state: COMPLETED
```

A final post-completion hash/sidecar/read-only check, `git diff --check`, scope status, checker run, and secret scan are performed after this TRACE update. `RESULT.md` remains frozen and is not modified.
