# G1082 TRACE — parity-preserving insertion covariance after square deletion

Date: 2026-09-02  
Durable child: `goldbach-g1082-260901`  
Logical session: `s_a993020ad330863d33ee4ad0`

## T01 — protocol / bind

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G1082.md`.  G1082 is not STRICT BLIND.  Exact durable child id `goldbach-g1082-260901` was identified from LWS and bound to this logical session.

No Lean/lake. No push. Writable scope: `outputs/G1082` only.

## T02 — starting source gate

Directly read frozen/hash-valid:

- G1020 — square deletion and parity-preserving crossed products;
- G1078 — hostile audit rejecting G1018's unfolded-to-physical all-sector closure;
- G1019 — generic centering / termwise Mertens barrier;
- G841 — raw scalar affine Möbius power estimate implies power Mertens / zeta advance;
- G623 — primitive affine family, unit-root relation, physical counts;
- G678 — low-excess determinant and low common gcd;
- G560 — exact high-R row geometry and ARK^2 restoration;
- G1016/G736 — two-delta transfer chronology.

Observed `outputs/G1079/RESULT.md` and `outputs/G1083/RESULT.md` while they were not read-only.  They are unfinished siblings and are not used positively.

## T03 — hostile ancestry correction

Frozen G1078 verdict: G1018 local all-sector transform is exact, but its promoted physical `Q^-1` deletion is invalid because it specializes an independently unfolded state to `E_1=E_2=0` before the full two-delta recombination and then restores the physical one-count after positivity.

Decision for G1082:

- do not import G1020's G1018-dependent all-sector physical closure;
- retain only statewise G1020 square/cross-product statements whose proofs are physical row algebra/counting;
- formulate any successor as physical-first after legal recombination.

## T04 — full-centered Liouville fusion

Let `lambda_L(n)=(-1)^Omega(n)` and

`gamma_K=beta_K^ne-lambda_K`.

Define

`tgamma_K(n)=lambda_L(n) gamma_K(n)`.

Because `beta_K^ne` is supported on two distinct primes,

`tgamma_K=beta_K^ne-lambda_K lambda_L`.

For every state with nonzero physical `mu(q1)mu(q2)`, q1,q2 are squarefree and `mu(q_i)=lambda_L(q_i)`.

Put

`x1=q2*b1`, `x2=q1*b2`.

Then exactly

`mu(q1)mu(q2) gamma(b1)conj(gamma(b2))`

`=lambda_L(x1)lambda_L(x2) tgamma(b1)conj(tgamma(b2))`.

No gcd condition is used.  Therefore the identity covers zero/one/two insertion levels coherently.

Also `x1-x2=N0*Delta` statewise.

## T05 — no fake parity gain

Expand only as a diagnostic:

`tgamma=beta^ne-lambda_K lambda_L`.

The zero-insertion term carries

`lambda_L(x1)lambda_L(x2)lambda_L(b1)lambda_L(b2)`

which simplifies exactly to `mu(q1)mu(q2)`.

Conclusion: the G841/G1019 raw Mertens channel is still exactly present if the compensated profile is split.  Liouville fusion is an exact theorem coordinate, not new cancellation.

## T06 — new target-gcd row identity

On a fixed gcd-descended row:

`q_j=q0+a0*j`, `b_j=b_*+r_*j`,

`a0*b_j-q_j*r_*=N0`, `(a0,r_*)=1`.

Let `d_*=(r_*,N0)`.

Modulo r_* gives `(b_j,r_*)=d_*`.

Then

`gcd(b_j,b_{j+Delta})=d_* gcd(b_j/d_*,Delta)`.

Exact.

## T07 — delete large target divisor in r_*

At fixed `(a0,c0)`, `r_*=c0+a0*k`, `(a0,c0)=1`, k-length `K_R=K^(1-o(1))`.

For each divisor d|N0 with d>H, d|r_* forces one k residue mod d.  Divisor union:

`#bad k << K_R/H * N^o` for H=K^theta.

Restore `(a0,c0)` count `A^2/e^2` and row-pair count `(Ke)^2`:

`S_bad << AR K^2 H^-1 N^o`.

New fixed-power component deletion.

## T08 — own gcd is target-forced on all centered states

Frozen G623 gives `(a0,q_j)=1`.

Modulo q_j:

`a0*b_j=N0 mod q_j`, hence

`(q_j,b_j)=(q_j,N0)`.

For d|N0,d>H, q_j divisible by d occupies one j residue mod d.  Thus a row has `<<J_e/H N^o` bad j; row pairs touching a bad endpoint are `<<J_e^2/H N^o`.

Restore outer states:

`S_own-gcd-bad << ARK^2 H^-1 N^o`.

This is important because it applies even when the centered factor is the scalar counterterm and no actual semiprime factorization exists.

## T09 — excess b-b gcd deletion

On d_*<=H, exact identity gives

`gcd(b1,b2)>d_*H => gcd(b1/d_*,Delta)>H`.

For fixed j, union over divisors s|b1/d_*, s>H gives

`#bad Delta << J_e/H N^o`.

Hence bad row pairs `<<J_e^2/H N^o`, and after outer restoration

`S_bbgcd-bad << ARK^2 H^-1 N^o`.

Survivor:

`d_*<=H`, `(q_i,b_i)<=H`, `(b1,b2)<=H^2`.

## T10 — full-centered crossed-product gcd collar

Elementary prime-wise inequality:

`gcd(ab,cd) | gcd(a,c)gcd(a,d)gcd(b,c)gcd(b,d)`.

For x1=q2 b1, x2=q1 b2:

`gcd(x1,x2) | gcd(q1,q2) gcd(q2,b2) gcd(q1,b1) gcd(b1,b2)`.

Inherited low-common-gcd hard core has `(q1,q2)=K^o`.

Therefore on the new survivor

`gcd(x1,x2)<=H^4 K^o=K^(4theta+o(1))`.

This is weaker than the exact actual--actual G1020 gcd identity, but unlike that identity it is legal on all centered insertion levels.

## T11 — diagnostics

Created `CHECKER.py` and ran it to `CHECKER.txt`.

Checks:

- full-centered Liouville cross-product identity: 5000 cases;
- affine determinant / d_* gcd identities: 5998 cases;
- Delta divisor union: 800 cases;
- target-gcd k union: 800 cases;
- own-gcd identity: 5000 cases;
- cross-product gcd product bound: 5000 cases.

Headline: `G1082_CHECKER_PASS`.

Finite diagnostics are not proof of asymptotic claims.

## T12 — final theorem interface

New exact survivor after legal physical restoration:

- large separation and inherited low determinant/modulus excess;
- G1020 square layer removed;
- `x1=q2b1`, `x2=q1b2`, `x1-x2=N0 Delta`;
- full-centered compensated profile `tgamma=beta^ne-lambda_K lambda_L`;
- `(r_*,N0)<=K^theta`;
- `(q_i,b_i)<=K^theta`;
- `(b1,b2)<=K^(2theta)`;
- `(x1,x2)<=K^(4theta+o(1))`;
- exact one-count/localizers and still-live signs retained.

Open target:

`|sum W lambda_L(x1)lambda_L(x2) tgamma(b1)conj(tgamma(b2))|`

`<< AR K^(2-delta) N^o`.

The gain must occur before expanding tgamma or taking a norm which erases it.

No audited frozen theorem read by G1082 supplies this estimate.

## T13 — classification

Promoted new G1082 results:

- full-centered Liouville cross-product identity: PROVED;
- target slope gcd identity: PROVED;
- own q-b gcd target identity: PROVED;
- large target slope gcd component: fixed-power deleted;
- large own q-b gcd component: fixed-power deleted;
- excess b-b common gcd component: fixed-power deleted;
- full-centered crossed-product almost-coprime collar: PROVED reduction.

Not promoted:

- G1018 all-sector physical closure: hostile FAIL/REPAIR from G1078;
- fixed-power or logarithmic final covariance: OPEN;
- M1: OPEN;
- Goldbach: OPEN.
