# G225 TRACE — hostile exact-algebra audit of Route102

Date: 2026-08-30
Durable child: `goldbach-g225-260830`
Logical session: `s_1085a9a405025fbd3ab40ee6`
Goal plan: `95f1c7ff05864968b4759ed36391a425`

## Protocol / isolation

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G225.md` before substantive audit work.
- Started a NEW Local Shell durable logical session and a Goal plan.
- Bound the session to `goldbach-g225-260830` with the required LWS command.
- No Lean/lake command was run.
- No git push was performed.
- Workspace writes were confined to `outputs/G225/`.

## Material read independently

Project notes:

- `synthesis/PARENT_ROUTE_086_symmetric_two_Mobius_coupled_minor_coordinate.md`
- `synthesis/PARENT_ROUTE_100_low_boundary_union_physical_parity_candidate.md`
- `synthesis/PARENT_ROUTE_101_negative_parity_mass_no_go.md`
- `synthesis/PARENT_ROUTE_102_truncated_mu_log_boundary_compression.md`
- `outputs/G219/RESULT.md`
- `outputs/G219/TRACE.md`
- `audit/route102_truncated_mu_log_check.py`

Primary-source spot check inherited through Route100/G219:

- `literature/murty_vatwani_chowla.pdf`
- SHA-256 independently recomputed as `8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`.
- PDF p.5, Proposition 3 independently extracted. It has the maximum over all residue classes, maximum over `y<=x`, and level `x^(1/2)/(log x)^B` for Möbius sums, matching the G219 statement.

This primary input is not needed for the Route102 algebra itself; it matters only to the imported Route100 claim that the low-boundary union has already been removed analytically.

## Independent derivation ledger

### 1. Truncated convolution

Started only from

`mu_>R = mu - mu_<=R`, `log = 1 * Lambda`, and `mu * 1 = delta_1`.

Derived

`Q_R = Lambda - (mu_<=R * 1) * Lambda = Lambda - M_R * Lambda`.

Separated the `m=1` term using `M_R(1)=1`, giving

`Q_R(n) = - sum_{m|n,m>1} M_R(m) Lambda(n/m)`.

No Route102 conclusion was assumed in the derivation.

### 2. Endpoint/support audit

For arbitrary real `R>=1`:

- `a>R` and `a<=R` partition the integer divisors exactly;
- `M_R(1)=1`;
- `M_R(m)=0` for integer `1<m<=R` because the full Möbius divisor sum is present;
- `Q_R(n)=0` for `n<=R`;
- `M_R(m)=1` for `R`-rough `m>R`;
- `M_R(p^k s)=0` for `p>R`, `1<s<=R`, any `k>=1`;
- `M_R(m)=M_R(rad(m))` because only squarefree divisors have nonzero Möbius weight.

The last identity is useful for repeated prime powers and was not emphasized enough in Route102.

### 3. High-prime recursion

For prime `p>R`, `(p,m)=1`, `m>1`, split divisors of `pm` into those not containing `p` and those containing it.

The first class is

`Q_R(m) + log(p) sum_{d|m,d>R} mu(d)`.

The second is

`- sum_{d|m} mu(d) log(m/d) = -Lambda(m)`.

Since the complete Möbius divisor sum vanishes for `m>1`, the high tail is `-M_R(m)`, proving

`Q_R(pm)=Q_R(m)-Lambda(m)-log(p) M_R(m)`.

No maximality of `p` was used. Therefore Route102's phrase “largest-prime recursion” is nomenclature, not a hypothesis.

The `m=1` case was kept separate and gives `Q_R(p)=0`.

### 4. Repeated-prime collar

Derived directly rather than recursively.

For `p>R`, `1<m<=R`, and `k>=1`, every nonzero Möbius divisor of `p^k m` above `R` has the form `pd`, `d|m`. Thus

`Q_R(p^k m) = - sum_{d|m} mu(d)[(k-1)log p + log(m/d)]`.

The `(k-1)log p` term vanishes because `m>1`; the other term is `-Lambda(m)`.

For `m=1`, the same direct formula gives `-(k-1)log p`.

This confirms the collar for non-squarefree `m` and for arbitrary repeated powers of the large prime.

### 5. Ordered-factor multiplicity audit

For fixed `x`, an ordered factorization `ab=x` with `a>R` is in bijection with a divisor `a|x`, with unique complement `b=x/a`.

Therefore the coefficient of total `x` in the first strict-high side is exactly `Q_R(x)`. The same holds on the second side. There is no `1/2`, symmetry multiplicity, or unordered-factor convention.

Consequently

`H_R^(0)(N)=sum_{x+y=N} Q_R(x)Q_R(y)`.

Checks of special cases:

- `b=1`: retained but zero because `log 1=0`;
- `d=1`: zero in the ordinary packet;
- repeated prime powers: each integer divisor occurs once; no prime-factor permutation multiplicity is introduced;
- non-squarefree Möbius divisors vanish termwise.

### 6. Boundary expansion

Substituted the `m>1` form of each `Q_R`. Writing `x=m1*r`, `y=m2*s` is a bijective divisor/quotient parametrization. The two minus signs cancel. This gives

`sum_{m1,m2>1} M_R(m1)M_R(m2) sum_{m1*r+m2*s=N} Lambda(r)Lambda(s)`.

The audit explicitly records that `Lambda` includes all prime powers, so this is not literally a pure prime-prime kernel.

### 7. Centered Route086 atom

For fixed total `y=cd`, the atom `d=1` occurs iff `c=y`. Under strict high `c>R`, this is exactly `y>R`, hence

`Q_R^G(y)=Q_R(y)+S(N) mu(y) 1_{y>R}`.

Thus

`H_R = H_R^(0) + S(N) E_R`,

`E_R=sum_{x+y=N,y>R} Q_R(x)mu(y)`.

Substitution of the boundary form gives

`E_R=-sum_{m>1} M_R(m) sum_{mr+y=N,y>R} Lambda(r)mu(y)`.

Again, proper prime powers in `r` remain present.

### 8. Total-product versus modulus scope

Nothing in `Q_R(pm)` says that the displayed prime `p` was in the original high Möbius divisor `a` of a particular `(a,b)` representation. After summing all high divisors of the total `n=ab`, the variable `p` is a factor of the total product.

Therefore Route102's warning is mandatory: the large-prime collar cannot be applied directly to a “giant prime factor of the original modulus” statement without first passing to total-product coordinates.

### 9. Buchstab recursion repair

Route102 equation (102.27) is correct when `p||m`.

If `m=pn` and `(p,n)=1`, squarefree divisors split into `e` and `pe`, giving

`M_R(m)=M_R(n)-M_{R/p}(n)`.

If `p^2|m`, this split fails because divisors `pe` with `p|e` are nonsquarefree and have Möbius zero, whereas `-mu(e)` need not be zero.

Explicit counterexample:

- `R=3`, `m=4`, `p=2`;
- `M_3(4)=mu(1)+mu(2)=0`;
- `M_3(2)-M_1.5(2)=0-1=-1`.

Safe repeated-power version:

`M_R(m)=M_R(rad(m))`, then remove `p` from `rad(m)`.

This is a correction of scope, not a refutation of the main Route102 compression.

## Independent finite checker

Created `outputs/G225/independent_check.py` from scratch. It does not import the parent checker.

Design difference from the parent script:

- no floating-point logarithms;
- `log n` is represented exactly by its prime-exponent vector;
- `Lambda(p^k)` is represented by the formal basis symbol `log p`;
- log-log products are formal quadratic monomials;
- all comparisons are exact integer coefficient comparisons.

Ranges include integer and noninteger cutoffs, including `R=2.5` and `R=5.5`.

The first development run of my checker produced a false mismatch at `R=3,N=50`. This was traced to a bug in the checker itself: Python `Counter` unary `+` discards negative coefficients, which is illegal for signed Möbius algebra. After removing that normalization and preserving signed formal coefficients, the rerun passed. This failed development run was not evidence against Route102.

Preserved checker output:

`G225 independent exact-formal finite audit: PASS`

It verifies:

- both exact `Q_R` formulas;
- support;
- high-prime recursion;
- collars and pure prime powers;
- direct four-variable strict-high-high sum versus grouped `Q_R` sum;
- `M_R`–`Lambda` expansion;
- centered Route086 term;
- valid `p||m` boundary recursion;
- the explicit repeated-prime counterexample to the naive recursion extension.

## Hostile findings / repairs

1. Main truncated convolution: survives.
2. Strict high-high regrouping: survives, with ordered multiplicities exact.
3. Centered atom: survives, asymmetric exactly as Route086 requires.
4. Prime powers: survive the algebra and must remain in the analytic kernels.
5. Non-squarefree factors: harmless under Möbius zero; `M_R` depends only on the radical.
6. Strict `>R` endpoint: correct for real or integer `R`.
7. Total-product scope: Route102 warning correct; no modulus inference allowed.
8. “largest prime” wording: unnecessary restriction/misnomer.
9. (102.27): must be repaired to `p||m` or radicalized form; unrestricted repeated-prime reading is false.
10. Goldbach: no closure obtained.

## Final status before freeze

Core Route102 exact algebra: **certified with the repairs above**.
Analytic estimation of the resulting boundary kernels: **open**.
Goldbach conjecture: **open**.

## Completion record

- RESULT.md SHA-256: `0B0F09A969CF7436C3BD16F530721FF850C75ED6E02441DA66C666537D052900`
- Independent checker rerun: PASS.
- `git diff --check -- outputs/G225`: clean at freeze time.
- No Lean/lake. No push.

## Durable completion / LWS reconciliation note

The first `child-complete` attempt was blocked by pre-existing spawn `spawn_4f45d44f9f8e4501`, initially in `WINDOW_BOUND` and then `RECONCILE_REQUIRED`. No prompt was replayed.

Read-only Win32/UIA inspection of the spawn's exact stored window established HWND `16713500`, Chrome PID `11060`, and canonical conversation `https://chatgpt.com/c/6a9329e3-bd50-83e8-91dc-267f3c56561c`. A transient “Too many requests” modal prevented the generic project-URL observer from proving the project-form URL, but the durable child protocol independently had the exact persisted G225 prompt and the official `child-adopt` command claimed this conversation as authoritative worker `worker_ef00c4ff98ee` for `goldbach-g225-260830`.

After asserting the child id, bound logical session, worker conversation identity, HWND and PID against the same registry, the supervisor's public Registry API was used for its explicitly allowed `RECONCILE_REQUIRED -> COMPLETED` child-spawn transition and to bind the adopted worker window. No SQLite edit, new browser send, or prompt replay occurred. The subsequent official `child-complete` succeeded with completion ref

`sha256:0B0F09A969CF7436C3BD16F530721FF850C75ED6E02441DA66C666537D052900`,

returning durable task status `completed`, generation `1`, protocol revision `4`, legacy task state `COMPLETED`.
