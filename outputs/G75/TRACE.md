# G75 TRACE — pre-modulus dispersion audit of the exact `Lambda*mu` physical block

Date: 2026-08-29  
Durable child: `goldbach-g75-260829`  
Logical session: `s_91db2c5b0bdc1e4c2ed7477a`  
Active run: `r_d73cf6056a0bcb200f8e9601`

## Setup / isolation

- Started a NEW Local Shell logical session in Goal mode.
- Bound it with
  `$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g75-260829 --session-id s_91db2c5b0bdc1e4c2ed7477a`.
- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G75.md`.
- User scope is stricter than the generic protocol: every substantive write is confined to `outputs/G75`.
- No Lean/lake. No push.

## Required parent material read

Read the requested parent routes and hostile audits:

- Route018 — unique divisor-shell obstruction;
- Route019 — exact FI neutralization and `Lambda*mu` physical block;
- Route021 — ABL large-shift/modulus-weight mismatch and DFI/BC exponent audit;
- Route033 — weighted short-prime Type-II escape;
- Route038 — partial cross-`j` positive-Möbius-slot cancellation;
- Route050 — binary Möbius kernel at the `Omega=4` endpoint;
- Route051 — F4 pair-energy barrier;
- G54, G56, G59, G60 RESULT+TRACE.

Also read the benchmark/interface material needed to interpret G75 correctly:

- Route006 exact triangular signed criterion;
- Route010 counterexample witness scale;
- Route011 exact physical `H`-block and moving endpoints;
- Route014 one-hole budgeted witness;
- Routes020/022 semiprime/MainProp and Kloosterman-fraction geometry;
- G61 high-order HB audit, so that the K=5 F4 picture is not mistaken for the stable high-order conclusion.

Primary theorem text checked directly:

- Bettin--Chandee theorem in `outputs/G56/bettin_chandee_primary.tex`;
- Blomer--Pascadi 2026 full general bilinear theorem in `literature/blomer_pascadi_2607.24311/main.tex`.

Current-literature status was checked for the tempting 2026 Kloosterman-fraction improvement: the stronger advertised Dong--Robles--Zeindler exponent was withdrawn after a missing `L^2` factor; it is not used.

## Exact algebra before choosing a modulus

Start from Route019:

`P_H = sum_{k~H,pb>alpha,pbk<N} (log p) mu(b) mu^2(pbk) Lambda(N-pbk)`.

The support `mu^2(pbk)=1` gives squarefree, pairwise-coprime `p,b,k`. On the primitive sector `(N,pbk)=1`, the reflected integer `w=N-pbk` is coprime to all three.

### Fixed-q sign audit

For squarefree `q` and `p|q`, `mu(q/p)=-mu(q)`. Therefore

`sum_{p b=q, p in P, b in B} log p mu(b)
 = -mu(q) sum_{p|q,p in P,q/p in B} log p`.

This is a decisive hostile correction to the optimistic pre-modulus narrative: **there is no cancellation between different p choices belonging to the same q**. If all p divisors are summed, this is exactly `-mu(q)log q`.

Thus retaining `p` can only help through factor-size/prime-support information or through a theorem that keeps the signed `mu(b)` across different moduli before Cauchy. It does not expose a hidden algebraic zero.

## Full additive equation before HB

Put `w=N-pbk`. The correct order is

`p b k + w = N`

first, followed only then by high-order HB:

`w=m_1...m_j n_1...n_j`.

The exact cell is therefore

`p b k + m_1...m_j n_1...n_j = N`

with coefficient

`(log p)mu(b)mu^2(pbk)(-1)^(j-1) C(K,j) prod mu(m_i) log n_1`.

G61 shows why increasing K is useful but not magical: with K=26 the low j<=3 cells are covered, yet a broad pure four-unweighted-effective-factor layer survives with compressed coefficient -1. Hence G75 must still solve a genuine signed multilinear endpoint, not merely choose a larger HB order.

## Orientation A: q=pb

For fixed integer q define

`K_-(q)=ceil(H)` and
`K_+(q)=min(ceil(2H)-1, floor((N-1)/q))`.

Then the reflected variable is exactly

`w=N-qk`, `K_-(q)<=k<=K_+(q)`.

So its precise extrema are `N-qK_+(q)` and `N-qK_-(q)`. In shorthand the physical interval is

`max(0,N-2Hq)<w<=N-Hq`,

but the integer formula above must be used at the boundary. The shape changes when `q>N/(2H)`.

After summing p,b, the modulus weight is `-mu(q)logq`. If squarefree k is opened, `mu^2(k)=sum_{c^2|k}mu(c)` and the prime progression modulus becomes `qc^2`, with `(c,q)=1`; this is the same exact square-divisor structure as Route011, not a new cancellation.

### ABL nonzero-frequency interface

Route021's audited phase is

`e( a1*h*(n1-n2)/q0 * overline(q1*a2*n0*n2*delta1)/(n1*delta2*q2) )`.

For G75, retain `q_i=p_i b_i`; the paired coefficient is

`log p1 log p2 mu(b1)mu(b2)`

with inherited squarefree/gcd indicators. This is the genuinely new signed factorized-modulus object.

ABL's published flexible coefficient does not lie on q1,q2, so it cannot absorb these weights. Freezing n1,n2,h makes DFI legal but quantitatively loses the necessary averaging.

## Orientation B: k

For fixed k, put d=pb and w=N-kd. Then

`d>alpha <=> 0<w<N-alpha*k`, with `w=N mod k`.

Thus the exact endpoint is the Route006 endpoint `Y_k=N-alpha k`.

Summing p,b gives the quotient form

`- sum_{k~H} mu^2(k) sum_{0<w<Y_k,w=N (mod k)} Lambda(w)
   mu((N-w)/k) log((N-w)/k)`

with the squarefree/coprime indicator on the quotient.

This exposes the other side of the obstruction: the arithmetic sign is now evaluated on `(N-w)/k`. Existing prime-in-AP and fixed-modulus Kloosterman estimates do not control this fixed-target quotient Möbius correlation pointwise. Opening it back into p,b simply restores the full additive equation.

## Gcd / nonprimitive check

If a prime divides both N and pbk, it also divides w=N-pbk. Nonzero Lambda(w) then forces w to be a power of that common prime. The same prime-power/nonprimitive split already audited in Routes006/011/G61 makes this sector power-negligible. On the remaining primitive sector `(w,pbk)=1`, so all subsequent HB factors are invertible modulo the chosen physical modulus whenever an inverse is invoked.

No G75 conclusion relies on silently assuming a gcd which is not forced or separately removed.

## Current theorem stress tests

### DFI at nu=1/5

Route021's exact frozen-variable DFI exponent gap is

`-1/96 + (47/48)nu`.

At `nu=1/5` I independently evaluated it as

`89/480 = 0.185416... > 0`.

So DFI is worse than direct q1,q2 counting by a fixed power.

### Bettin--Chandee with h retained

The two relative gaps are

`-1/40+(4/5)nu` and `-1/16+(7/8)nu`.

At `nu=1/5` I independently evaluated

`27/200 = 0.135`, `9/80 = 0.1125`.

Both are worse than direct counting. Prime support only offers logarithmic sparsity and cannot repair either fixed power.

### Route033 comparison

G56's weighted BC theorem does accept an arbitrary long arithmetic coefficient when a **genuinely short prime** is isolated. That verifies a real pre-modulus payoff in short-factor cells. It does not reach the balanced p,b~x^(1/4) sector.

### Fixed-modulus Pascadi / Blomer--Pascadi

For G59's strongest nearby pre-a^theta insertion the actual geometry is

`M=x^(1/4), N=x^(7/20), c=x^(11/20)`.

Restoring all outer factors gives exponent 31/20-delta against target 27/20, so a pointwise fixed-c theorem needs `delta>1/5`. The optimistic Pascadi factor-sensitive gain is only `delta=1/60`, leaving `11/60`.

I independently specialized the full Blomer--Pascadi general theorem to the same lengths. The five H-term exponents are

`-1/128, -1/64, +1/150, +1/360, -1/75`.

The positive `+1/150` term means the theorem is not nontrivial in this exact unbalanced cell. The headline balanced `c^-1/32` statement therefore cannot be inserted here.

Even granting fictitious headline savings outside their hypotheses cannot repair the outer deficit: `c^-1/12` leaves `37/240`, and `c^-1/32` leaves `117/640` relative to the required `1/5`.

## Cancellation routes cross-check

- G54/Wu: exact complement-side cancellation is genuine but does not transport through Route006 centering plus later Cauchy/absolute values.
- Route038/G60: positive-m cross-j cancellation is pre-localization; K=5,t=2 kills Omega<=3 but source roughness only reaches O(x/log^2) at Omega=4, not little-o.
- Route050: residual endpoint is a binary fixed-reflection Möbius kernel.
- Route051: pairwise Cauchy/large-sieve energy loses the density logs; a successful argument must act before that norm collapse.

These are all consistent with the G75 conclusion: preserve signed arithmetic structure farther into dispersion, but no current theorem executes the final step.

## Witness-scale check

Route010 forces, under a large counterexample, some dyadic block

`E_triangle,H <= -(2 e^gamma log 2-o(1)) N/log^2 N`.

Hence a safe closure target is `max(0,-E_triangle,H)=o(N/log^2N)` for every remaining block. Route014 can demand an even stronger block threshold for certain least-missing-prime profiles.

This is why an inner x^-delta statement was not accepted unless all outer sums were restored.

## New theorem interface isolated

The broad Route021 target allowed arbitrary arithmetic weights on the moving Kloosterman moduli. G75 narrows this to the exact FI factorization.

Required schematic nonzero-frequency form:

`sum_{p1,b1,p2,b2} logp1 logp2 mu(b1)mu(b2)
 sum_{n1,n2} beta(n1)conj(beta(n2))
 sum_{0<|h|<H'} W
 e( a1*h*(n1-n2)/q0 * overline((p1b1)*a2*n0*n2*delta1)/(n1*delta2*(p2b2)) )`.

W contains only the exact inherited squarefree/coprime/moving-endpoint localization. The estimate must be taken **before** absolute values in b1,b2 and must retain n1,n2,h jointly. It only needs enough final slack to yield o(N/log^2N) after all normalizations/cell sums; it need not hold for arbitrary modulus weights.

No published theorem checked in this task proves this `SFI-ABL` estimate.

## Provisional-to-final verdict

- Exact pre-modulus factorization: useful theorem interface, but no hidden intra-q cancellation.
- q=pb orientation: obstructed by signed arithmetic weight on moving Kloosterman moduli.
- k orientation: obstructed by quotient Möbius fixed-shift correlation.
- Existing DFI/BC/current fixed-modulus bilinear Kloosterman inputs: quantitatively insufficient after exact exponent/outer restoration.
- Short-prime subcells: Route033 remains a legitimate partial escape.
- Weakest new reusable target found: exact-FI signed factorized ABL/dispersion estimate `SFI-ABL`.
- Goldbach remains open.

Final verification, hash, and durable child completion follow after writing these artifacts.

## Final verification / completion

- `outputs/G75` contains exactly `RESULT.md` and `TRACE.md` as task artifacts.
- `git diff --check -- outputs/G75` produced no whitespace error.
- Stable RESULT SHA-256:
  `22f5adf8f491a681b233eb1189a2f07ab70700a3c0b7bbdc81cb049c4bf68e16`.
- Durable LWS completion command used:
  `$env:PYTHONPATH='src'; python -m lws child-complete goldbach-g75-260829 --completion-ref 'sha256:22f5adf8f491a681b233eb1189a2f07ab70700a3c0b7bbdc81cb049c4bf68e16' --json`.
- Supervisor returned `durable_task_status=completed`, `legacy_task_state=COMPLETED`, generation 1, protocol revision 4.
- Reiterated restrictions: no Lean/lake; no push; no write outside `outputs/G75` in the Goldbach workspace.
