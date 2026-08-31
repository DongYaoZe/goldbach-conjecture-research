# G710 TRACE — pre-determinant four-structure M1 attack

Date: 2026-08-31
Durable child: `goldbach-g710-260831`
Logical session: `s_59b1b2c3e49f4f9b6599561f`

## T00 — setup

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G710.md`. Bound the new Goal-mode logical session to `goldbach-g710-260831`. Only `outputs/G710` is writable. No Lean/lake. No push.

## T01 — hostile-certified starting packet

Read Routes289/304/343 and supporting G549/G563/G631/G641/G678/G694.

Maintained scales:

```text
Q=N^(1/2), A=Q/K, R=Q K^(-o(1)), K_R=RK/Q=K^(1-o(1)).
trivial centered mean-square = A R K^2 N^o(1).
```

The hard low-excess packet retains large row separation, low shared gcd/huge lcm, own/cross units, no shared semiprime prime, `mu(q1)mu(q2)`, two true `beta_K^circ` coefficients and the exact common-u selector. Route343 deletes `h_{q1}(Delta)>K^eta` and proves post-determinant character flatness.

## T02 — source interface audit

Read primary Bettin–Chandee TeX. Corollary 1 treats `m1 n2-m2 n1=Delta` with arbitrary coefficients on two variables and smooth derivative-controlled weights on the other two. M1 has four indispensable arithmetic structures, so this is a two-slot deficit. No positive use.

Read cached primary Ganguly–Guria determinant source. Its displayed determinant-surface theorem uses smooth compactly-supported product weights. It does not supply four arbitrary arithmetic slots. No positive use.

Conclusion: determinant prime separation does not by itself solve the coefficient-slot problem.

## T03 — exact pre-determinant two-circle coordinate

On one reduced gcd fibre write

```text
q_j=q0+a0 j,
B_j=B0+c0 j,
b_{j,k}=B_j+q_j k,
a0 B0-q0 c0=N0.
```

For two rows define the original physical equations

```text
E1=a0 b1-q1 r0-N0,
E2=a0 b2-q2 r0-N0.
```

The common `r0` retains the physical one-count coupling. Exact orthogonality gives

```text
1_{E1=0}1_{E2=0}
 = integral_0^1 integral_0^1 e(alpha E1-beta E2) d alpha d beta.
```

The phase is

```text
a0(alpha b1-beta b2)
-r0(alpha q1-beta q2)
-N0(alpha-beta).
```

Before either orthogonality is executed, all four arithmetic weights `mu(q1),mu(q2),beta_K^circ(b1),conj(beta_K^circ(b2))` are simultaneously present.

## T04 — determinant is a collapsed circle direction

Set `xi=alpha-beta`, `eta=beta`. Then

```text
alpha E1-beta E2 = xi E1 + eta(E1-E2).
```

Executing eta-orthogonality first imposes

```text
a0(b1-b2)-r0(q1-q2)=0.
```

Since `q2-q1=a0 Delta`, this gives `b2-b1=r0 Delta`. Combining with `E1=0`,

```text
q2 b1-q1 b2 = Delta(a0 b1-q1 r0)=N0 Delta.
```

Thus the determinant fibre is exactly what appears after one circle-frequency direction has already collapsed. A one-frequency-first delta/circle method followed by determinant characters has returned to Route343/G694.

Status: exact/proved lemma.

## T05 — stronger flatness before the final determinant

Assume only one physical equation `a0 b_i-q_i r0=N0`. On the primitive unit face,

```text
a0 b_i == N0 (mod q_i).
```

Hence every character modulo `q_i` satisfies

```text
chi_i(a0 b_i inverse(N0))=1,
```

and the additive congruence detector is also identically one on the selected support.

Therefore merely inserting characters “before the final determinant” is still tautological if either individual physical equation has already been projected. A useful transform must act before both delta selections are completed, or estimate them simultaneously.

Status: exact/proved lemma.

## T06 — mixed-character Burgess near-miss

For a genuinely nonresonant product character with primitive conductor

```text
C_psi=N^(1-o(1)),
```

the physical short variable has

```text
A=N^(1/2-kappa), kappa<1/12.
```

Read D. R. Heath-Brown, `Burgess's Bounds for Character Sums`, primary cached text. Its cube-free primitive-conductor Burgess bound gives

```text
sum_{x<n<=x+A} psi(n)
 << A^(1-1/r) C_psi^((r+1)/(4 r^2)+eps).
```

Relative endpoint exponents at `kappa=1/12` are:

```text
r=2: -1/48
r=3: -1/36.
```

Thus an individual near-full-conductor nonresonant mixed-character mode has genuine fixed-power room.

However modewise Burgess cannot reconstruct a sparse physical residue selector. A principal density `A/C_psi` compared with uniform nonprincipal error `A N^(-1/36+o(1))` has ratio

```text
C_psi N^(-1/36+o(1))=N^(35/36+o(1)).
```

So triangle summation loses catastrophically. Any useful character proof needs vector-valued covariance across modes/conductors and both semiprime/Mobius structures before positivity. Low-conductor/resonant product characters remain a separate sector.

## T07 — semiprime opening check

Rechecked hostile-certified strict-M1 factor sizes:

```text
P/K^2 >= N^(1/6+eta_P),
T1/K^2 >= N^(1/12+eta_T).
```

Opening either prime factor gives at most one hit on a short `j` or `k` fibre. This is incidence sparsity, but positive counting/sieve only supplies density/logarithmic effects, not the requested fixed `K^-delta` covariance. No new component deletion is claimed.

## T08 — final missing theorem

The shortest theorem is genuinely pre-determinant. For the complete low-excess state `X`, with all physical gcd/conductor/localizer and common-quotient data retained, define

```text
F_pre = sum_X mu(q1)mu(q2)
        beta_K^circ(b1)conj(beta_K^circ(b2)) W_X
        1_{E1=0}1_{E2=0}.
```

Need, for some fixed `delta>0`,

```text
|F_pre| << A R K^(2-delta) N^o(1).
```

Equivalently insert the exact two-circle representation and keep both frequencies active until the four arithmetic structures have been jointly estimated. No source-legal theorem proving this was found.

## T09 — checker

Created and ran `outputs/G710/CHECKER.py`; persisted output in `checker.txt`.

```text
ALL G710 EXACT CHECKS PASSED
affine_four_corner_checks 900
two_circle_phase_checks 2
finite_delta_checks 7
physical_detector_flat_modes 7
Burgess relative exponents at kappa=1/12: r=2 -1/48 r=3 -1/36
Burgess-vs-sparse-detector exponent gap 35/36
```

Finite checks are diagnostic only.

## T10 — provenance

Hashes recorded:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
e9452540c2a0b5d311a319d5bdf0c4482a1ceeadca00a3e902e771cfbeca0aa4  tasks/G710.md
683f001cf79be543ff2f04912c63247ab7587741451c252f67404718f71ea7e0  Route289
259ae83e07899314348ece0758307275c51669242186b0e4c7f0b03a61bf80c8  Route304
ca9e5738d378b4a60dce2b242b983be0ed6d679cd74bf85a631e722d0381a4a6  Route343
7ed2d2b303ad3ae6b9f38795e457ec5f4198e1a9fa49f6dcb96b19c8c39f7457  G694 RESULT
6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e  Bettin-Chandee primary TeX
f02f3f23a0c21c37866b2243673596ee816210522a7dad3ac816e1f34af08441  Ganguly-Guria primary TeX
fb80051d07ff02159861285107e8367f81db6de7f46b3a2f261ce99bfc42813d  Heath-Brown Burgess primary text
```

One hash command and one long TRACE write encountered transient MCP 502 transport errors; both were retried with smaller calls. No mathematical result depended on those failed transport calls.

## T11 — continuation

The first web turn ended after the mathematical core and `CHECKER.py` were created, before final repository protocol. On user `continue`, the same logical session was resumed. The checker passed, `RESULT.md` was written self-contained, and this TRACE was created. Final freeze/hash/scope/secret/durable-completion evidence is appended below after those operations.

Verdict fixed before finalization: structural sharpening and no-go only; no full low-excess `K^-delta` theorem. M1 OPEN. Goldbach OPEN.

## T12 — frozen RESULT / validation

Final pre-completion validation passed:

- checker: PASS;
- UTF-8: no replacement characters in RESULT or TRACE;
- `RESULT.md` frozen read-only;
- RESULT SHA-256: `9fda57dd2033d4921c86d3923e12d2255ce8932a94191eb2b17de00aaa895a4b`;
- post-freeze recomputation matches `RESULT.sha256`;
- owned files only under `outputs/G710`;
- scoped `git status --short -- outputs/G710` reports only the new output tree;
- `git diff --check -- outputs/G710` clean;
- secret scan: no findings;
- no Lean/lake; no push/reset/rebase/clean.

The frozen RESULT is not modified after this point.

## T13 — durable completion

`lws child-complete` succeeded for `goldbach-g710-260831`:

- durable status: `completed`;
- completion ref: `sha256:9fda57dd2033d4921c86d3923e12d2255ce8932a94191eb2b17de00aaa895a4b`;
- generation: `0`;
- protocol revision: `1`;
- legacy state: `COMPLETED`.

The frozen RESULT was not modified by completion.
