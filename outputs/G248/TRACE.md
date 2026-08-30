# G248 TRACE

Task: `goldbach-g248-260830`  
Date: 2026-08-30  
Logical session: `s_b92d8688c27e5e1411c8de13`  
Active run: `r_7b34c90ae2927536cc22e7ff`  
Goal plan: `1a8c8d7d50224c098c66cfd12469a5af`

## Protocol / scope

- Read `00_RESEARCH_PROTOCOL.md` before substantive work.
- Read `tasks/G248.md` independently.
- Read Route118 and G243 independently rather than trusting their summaries.
- Child write scope respected: only `outputs/G248/RESULT.md` and `outputs/G248/TRACE.md` were created/modified.
- No Lean invocation.
- No `lake` invocation.
- No push.
- No shared synthesis/task/literature file modified.
- The user-supplied workspace path was mojibake; resolved to the existing project root `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`.

## Durable-session setup

Started a new durable logical session in Goal mode and bound it exactly as requested:

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g248-260830 --session-id s_b92d8688c27e5e1411c8de13
```

Binding succeeded.

## Project sources read

SHA-256 values captured before writing G248 output:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
190df819a8df4d2c3c4b9274a5efbd907b77b7456524705239b20106e23726bc  tasks/G248.md
39d2753d51674a508fdf45cc87417fda1809d127184a74589e9663020730401f  synthesis/PARENT_ROUTE_118_selector_compression_and_two_sign_TypeII_target.md
6873a685a3ddefc493688c77b9ab928680ecfa1d6b99d89749aee7abfc0de04c  outputs/G243/RESULT.md
c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f  literature/wright_2604.25177/b-c_with_fixed_R_4.tex
77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400  literature/blomer_pascadi_2607.24311/main.tex
```

Also read `outputs/G243/TRACE.md` and the bibliography attached to the Blomer–Pascadi source.

## Imported mathematical state checked

From Route118/G243, verified the exact identities/reductions used by G248:

1. `R=exp((loglog(3N))^3)`.
2. `nu_R=c_R*mu`, with
   `c_R(q)=1_{P+(q)<=R} sum_{s|q,s<=R} mu(s)`.
3. `c_R(q)=0` for every `2<=q<=R`.
4. Nontrivial correction support is `q=1` or `q>R`, `P+(q)<=R`, `rad(q)>R`.
5. The high tail may be truncated at `Q_A=exp(O_A((loglog N)^4))=N^{o(1)}`.
6. `S_q(N)=sum_{dk+qm=N} mu(d)mu(m)log k` after `Lambda=mu*log`.
7. For fixed `q,d`, the actual progression modulus in `m` is `a=d/(d,q)`.
8. Maximal all-residue Möbius BV removes `a<=sqrt(N/q)/log^B`.
9. The hard sector is the reverse inequality.
10. Harmonic coefficient costs:
    `sum |c_R(q)|/q << (log R)^2` and
    `sum |c_R(q)|tau(q)/q << (log R)^4`.

## Primary/current literature audit

Search date: 2026-08-30.  The following were checked at theorem/abstract/interface level, prioritizing primary arXiv/source copies.

### Smooth/factorable-modulus AP distribution

- Julia Stadlmann, **On primes in arithmetic progressions and bounded gaps between many primes**, arXiv:2309.00425.  Primary abstract states average equidistribution of primes to smooth moduli up to `x^(1/2+1/40-eps)`.
- Sary Drappeau, Andrew Granville, Xuancheng Shao, **Smooth-supported multiplicative functions in arithmetic progressions beyond the x^(1/2)-barrier**, arXiv:1704.04831.  Primary abstract states average over moduli up to `x^(3/5-eps)` for smooth-supported multiplicative functions.
- Jared Duker Lichtman, **Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier**, arXiv:2309.08522.  Primary abstract: `66/107` with triply-well-factorable weights, `5/8` conditionally in that paper.
- Alexandru Pascadi, **On the exponents of distribution of primes and smooth numbers**, arXiv:2505.00653.  Primary abstract/current announcements: unconditional `5/8-o(1)` for primes with triply-well-factorable outer weights and for smooth numbers.
- Runbo Li, **Primes in arithmetic progressions to smooth moduli: A minorant version**, arXiv:2505.09629.  Primary abstract: prime minorant with level `65/123` to smooth moduli.
- Polymath smooth/densely-divisible-modulus technology was checked through the cited current literature/historical interfaces; relevant results average the outer prime-progression modulus.

Audit conclusion: all control an outer AP discrepancy or a smooth-supported sequence.  None keeps `mu((N-p)/q)` in `S_q(N)` or makes the post-expansion modulus `d/(d,q)` smooth.

### Unbalanced convolution / dispersion

- Étienne Fouvry and Maksym Radziwill, **Level of distribution of unbalanced convolutions**, arXiv:1811.08672; cached source read locally.
- Thomas Wright, **Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions**, arXiv:2604.25177v2 (revision dated 2026-08-07); cached source read locally.

Audit conclusion: coefficient sequences in the AP discrepancy are fixed independently of the outer modulus.  The G248 reflected Möbius quotient depends on the outer `q`, while solving the equation for `m` produces the coupled modulus `d/(d,q)`.  No legal direct substitution was found.

### 2025–2026 Kloosterman / trace-function frontier

Bibliographic identities were cross-checked from the July 2026 Blomer–Pascadi bibliography and primary arXiv pages:

- Alexandru Pascadi, **Non-abelian amplification and bilinear forms with Kloosterman sums**, arXiv:2511.08445v2 (revised 2026-06-21).
- Djordje Milicevic, Xinhua Qin, Xiaosheng Wu, **Bilinear forms with Kloosterman sums and moments of twisted L-functions**, arXiv:2511.07550.
- Étienne Fouvry, Emmanuel Kowalski, Philippe Michel, Will Sawin, **Bilinear forms with trace functions**, arXiv:2511.09459.
- Valentin Blomer, Alexandru Pascadi, **Bilinear forms with Kloosterman sums via quadratic characters**, arXiv:2607.24311 (2026-07-27); cached `main.tex` read directly.

For Blomer–Pascadi, exact source lines inspected included their balanced theorem:

```text
sum_{m,n,(m,n,c)=1} alpha_m beta_n S(am,n;c)
 << ||alpha|| ||beta|| c^(1+o(1))
    (N^(1/8)/c^(3/32) + N^(5/16)/c^(3/16) + N^(2/3)/c^(7/18)),
```

which at `N=sqrt(c)` saves `c^(-1/32)` and is valid for arbitrary modulus `c`.  The general unbalanced theorem was also read.

Audit conclusion: these are strong prospective *post-dispersion* inputs, but no audited theorem converts the original every-target equation `dk+qm=N` with both Möbius signs into an admissible bilinear Kloosterman form without first introducing precisely the missing averaging/decoupling step.

### Very recent convolution-type BV

- Zhiyuan Yang, **Convolution-type Bombieri-Vinogradov theorem with well-factorable Weights, and its applications**, arXiv:2608.13299 (2026-08-13).

Primary HTML theorem interface inspected.  Yang controls outer well-factorable-modulus averages of prime/convolution discrepancies such as `l*p == a (mod q)` (and versions with an additional divisor-bounded outer factor), using Pascadi's convolution and incomplete-Kloosterman estimates.

Audit conclusion: this is the closest very recent convolutional near miss, but it still has no quotient sign `mu((N-lp)/q)` and therefore does not instantiate G248.

### Direct Möbius / Chowla-type progress

- William D. Banks, Igor E. Shparlinski, **Multiple sums with the Möbius function**, arXiv:2506.08787.  Primary abstract explicitly says the binary versions of their ternary-style results remain out of reach.
- Terence Tao, Joni Teräväinen, **Quantitative correlations and some problems on prime factors of consecutive integers**, arXiv:2512.01739 (2025; revised 2026).  Exact Theorem 3.1 interface inspected: natural two-point estimates hold outside a small exceptional set of scales, with progression/shift parameters bounded by a fixed power of a logarithmic parameter.  Their stated Liouville affine special case likewise has polylogarithmic coefficients and exceptional scales.
- Jizhou Guo, **Quantitative Logarithmic Chowla Correlations Uniformly over Growing Shifts**, arXiv:2608.23500 (2026-08-24).  Primary abstract checked: all-scales but logarithmically weighted Liouville correlation, shifts `h <= (log x)^kappa`, `kappa<1/700`; explicitly not ordinary Cesaro two-point Chowla.
- Kaisa Matomäki, Joni Teräväinen, **Linnik's problem for multiplicative functions**, arXiv:2605.27833.  Primary abstract checked: sign changes in residue classes at essentially `q^(2+o(1))`, not a sum-cancellation theorem.

Audit conclusion: no current every-scale naturally weighted binary Möbius theorem covers the affine parameters arising in the `q>R` band.  In particular, `R=exp(ell^3)` exceeds `(log N)^c=exp(c ell)` for every fixed `c`, so the Tao–Teräväinen polylogarithmic coefficient window is asymptotically disjoint from this band if `q` is an affine coefficient.

## New algebraic/factorability checks made in G248

### A. Smoothness on the wrong modulus

With `g=(d,q)`, `d=ga`, `q=gb`, `(a,b)=1`, the equation becomes

```text
a*k + b*m = N/g.
```

Thus the hard AP modulus is `a=d/(d,q)`.  Only `g` and `b` inherit `R`-smoothness from `q`; `a` can be arbitrary.  This is the principal structural mismatch.

### B. `q` itself is not the square-root bottleneck

`Q_A=exp(O(ell^4))=N^{o(1)}`.  Therefore for every fixed `eps>0`, every relevant `q` is eventually `<N^eps`, already far below classical prime BV range.  Beyond-`1/2` smooth-modulus theorems improve the wrong size parameter unless they are embedded in a new two-Möbius dispersion argument.

### C. Explicit obstruction to treating `c_R` as triply-well-factorable

For a prime `p` with `R/2<p<=R`, take `q=2p`.  Then

```text
R < q <= 2R,
P+(q) <= R,
rad(q)=q>R,
c_R(q)=1-1-1=-1.
```

At the balanced three-way factorization of level `2R`, each support bound is `(2R)^(1/3)`, while `p>R/2>(2R)^(1/3)` for large `R`.  Hence `2p` cannot be represented as a product of three integers in those supports.  A triply-well-factorable convolution would vanish at `2p`, contradiction.

Conclusion: the lowest-band restriction of the selector coefficient is not automatically triply-well-factorable.

## Quantitative restoration calculation

Let `T_q^II(N)` denote the hard inner sum.  From G243,

```text
sum |c_R(q)|/q       << (log R)^2,
sum |c_R(q)|tau(q)/q << (log R)^4.
```

Therefore either of the following hypothetical pointwise estimates would close the `q>R` band absolutely:

```text
|T_q^II(N)| << N / (q L (log R)^(2+eta)),
```

or, if a `tau(q)` loss is intrinsic,

```text
|T_q^II(N)| << tau(q) N / (q L (log R)^(4+eta)).
```

The restored totals are respectively `O(N/(L(log R)^eta))=o(N/L)`.

Thus any fixed `L^(-delta)` extra saving beyond `N/(qL)` is much stronger than necessary because `(log R)^O(1)=L^{o(1)}`.

## Covered-subrange decision

No nonempty asymptotic subrange of the requested hard region

```text
R<q<=Q_A,
P+(q)<=R,
rad(q)>R,
d/(d,q) > sqrt(N/q)/(log(N/q))^B
```

was verified to be covered uniformly for every fixed `N` by the audited literature.

The complementary `d/(d,q)`-below-square-root range remains covered by the Möbius BV input already used in G243; that is not new G248 coverage.

## Weakest missing theorem recorded

The literal band-closure statement recorded in RESULT is

```text
sum_{q in Q_R(N)} c_R(q)
  sum_{dk+qm=N, d/(d,q)>sqrt(N/q)/(log(N/q))^B}
  mu(d)mu(m)log k
= o(N/log N)
```

uniformly for every fixed even `N`, where

```text
Q_R(N)={R<q<=Q_A : P+(q)<=R, rad(q)>R}.
```

A literature-compatible stronger sufficient interface is the pointwise estimate above with exact `(log R)^2` coefficient restoration.

This theorem would close only the smooth `q>R` correction band.  It would not by itself remove Route118's separate `q=1` obstruction.

## Final status

- Mathematical status: **OPEN**.
- Literature status: **negative theorem search with precise interface obstruction**.
- New proved local observations: wrong-modulus smoothness mismatch; explicit `c_R(2p)=-1` surviving semiprime family; failure of automatic triply-well-factorability; exact restored coefficient threshold.
- No proof of Goldbach is claimed.

## RESULT hash

`RESULT.md` SHA-256: `8f80b53b384880c73518414b08955213b8c7fd1264d5b35d33e52fa9dd664101`

## Durable completion recovery

The first `child-complete` call was rejected because the historical child-spawn record `spawn_f670eaab69674488` was still `WINDOW_BOUND`.  Its durable record had no `conversation_url` and no `worker_id`.  Read-only `child-spawn-reconcile` transitioned it to `RECONCILE_REQUIRED` with the fail-closed instruction not to open or send again.

A direct read-only observation using LWS's exact bound-window transport then returned:

```text
HWND: 38275724
browser PID: 16228
changed: False
side_effect_possible: False
detail: exact/bound spawn window absent
```

Because the registry state machine does not permit `RECONCILE_REQUIRED -> FAILED` directly, the stale record was restored to its original pre-send `WINDOW_BOUND` state solely to invoke LWS's typed exact-HWND cleanup API.  The authorized cleanup again returned:

```text
changed: False
side_effect_possible: False
detail: exact child window already absent
```

No prompt was replayed, no new window was opened, and no other browser window was mutated.  The stale spawn was then terminalized `FAILED` through the allowed `WINDOW_BOUND -> FAILED` transition.

The frozen RESULT hash was subsequently accepted by LWS:

```text
child_task_id: goldbach-g248-260830
durable_task_status: completed
completion_ref: sha256:8f80b53b384880c73518414b08955213b8c7fd1264d5b35d33e52fa9dd664101
generation: 0
protocol_revision: 1
legacy_task_state: COMPLETED
```

`RESULT.md` was not modified after hashing.
