# G152 TRACE — hostile subpower minor/pre-Cauchy audit

Date: 2026-08-29
Durable child: `goldbach-g152-260829`
Logical session: `s_59df09e995a4a10d46331604`
Active run: `r_6da0f3e850e0b69f16bf9f3d`
Status: completed

Hard constraints observed: child writes only under `outputs/G152`; no Lean/lake; no push.

## 0. Protocol / task / binding

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G152.md` in full. Started a new Goal-mode durable logical session and bound it exactly with

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g152-260829 --session-id s_59df09e995a4a10d46331604
```

Binding returned `goldbach-g152-260829 session=s_59df09e995a4a10d46331604`.

G152 target: with `alpha0=exp((log log(3N))^3)`, assume only the Route081 rough-harmonic major cancellation actually justified, and attack the remaining fixed-target minor/pre-Cauchy correlation without destroying the Route080 whole-packet cross-sector cancellation.

## 1. Mandatory route / audit packet read

Read in full:

- Route064 subpower centered-kernel + least-prime reductions;
- Route065 alpha tradeoff / parity density;
- Route070 exact pre-Cauchy additive-product interface;
- Route079 fixed-power c-band / Dickman major cancellation;
- Route080 mixed subpower-to-one-third physical bridge;
- Route081 subpower rough-harmonic zero-free candidate;
- G126, G131, G132, G144, G145, G146, G148 (`TRACE.md` and `RESULT.md` where present).

At read time `outputs/G150` and `outputs/G151` were absent, so there was nothing available to consume from those optional sibling audits.

Key inherited constraints retained rather than re-proved:

1. Route070 peel is exact and norm-preserving before Cauchy:
   `mu(r)=-(1/log r) sum_{cd=r} mu(c)Lambda(d)` on squarefree support, leading after reflected Vaughan to `ab+pcd=N`.
2. Recombining all `c,d` for fixed `r` reconstructs the original parity coefficient; same-frequency peel pieces are not independent cancellation sources (G131/G146).
3. The fixed prime-only `c` box isolated by G132 is locally easy after G144/G145: two-linear-form Selberg/Brun gives unbounded log saving. It is therefore not the global blocker.
4. Route080 is a WHOLE physical-packet identity. No sectorwise or factorwise transport from `alpha0` to `N^(1/3)` is legal after abs/Cauchy/localization.
5. Route081, even if granted, cancels only the hyperbolic rough-Mobius harmonic major core. It does not imply a fixed-N minor estimate.

## 2. Primary-source checks completed so far

### 2.1 Davenport / complete Mobius or Liouville exponential cancellation

The original Davenport 1937 result is cited by G132. A modern exact text-searchable formulation in the cached Matomaki-Radziwill-Tao source records the classical Davenport strength (there stated for Liouville):

`sup_alpha |sum_{n<=X} lambda(n)e(alpha n)| <<_A X log^{-A}X` for every `A>0`.

G132 records the corresponding classical Mobius statement

`sup_theta |sum_{n<=X} mu(n)e(theta n)| <<_A X/log^A X`.

Important scope point for G152: this is a theorem about the COMPLETE multiplicative sequence. No selector `1_{P^-(n)>y}`, moving least-prime cutoff, or fixed factorization cell appears in the theorem statement.

### 2.2 Vaughan prime exponential sum

Directly attempted the author-hosted primary scan R. C. Vaughan, *Sommes trigonometriques sur les nombres premiers* (1977), `CR77.pdf`; the scan is image-only in the local parser. The current Bhowmik-Grimmelt Goldbach source restates the Vinogradov-Vaughan estimate exactly:

`S_Lambda(theta) << (N q^{-1/2}+N^{4/5}+(Nq)^{1/2})(log N)^4`
when `|theta-a/q|<q^{-2}` and `(a,q)=1`.

This is a pointwise prime-polynomial bound. It is not a fixed-target coefficient bound for a product with a selected Mobius polynomial.

### 2.3 Bettin-Chandee primary source

Read the primary TeX `outputs/G55/bettin_chandee_primary.tex`, especially Theorem `thm:boundTri`. Its object is

`sum_{a,m,n,(m,n)=1} alpha_m beta_n nu_a e(theta*a*bar(m)/n)`

with arbitrary coefficient sequences controlled by L2 norms, and the theorem gives reciprocal-phase Kloosterman-fraction savings. This is downstream reciprocal-phase geometry after dispersion; it is not the original additive fixed-target equation `ab+pcd=N` before Cauchy.

### 2.4 Wright 2026 primary source

Read `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`, including the new fixed-factor Kloosterman theorem and its convolution corollaries. The paper requires a multiplicative congruence/distribution interface and Siegel-Walfisz coefficient in a modulus average. It explicitly describes the difficulty of such convolution distribution and does not provide the Route070 signed `q=pc` additive fixed-target theorem.

### 2.5 Assing-Blomer-Li primary source

Read `literature/assing_blomer_li_2005.13915.tex`, especially Theorem `PrimeAp`, Theorem `thm-dr`, shifted-convolution Theorem `thm1`, and Proposition `lem9`. Their machinery is genuinely uniform in large additive shifts for divisor/automorphic convolution coefficients and prime APs, but the coefficient classes are generalized divisor / Hecke-eigenvalue structures after Vaughan/Heath-Brown decomposition. None states a theorem for the least-prime signed coefficient `lambda_t(q)` or for selected Mobius against `Lambda(N-qr)` at a prescribed N.

### 2.6 Lichtman shifted-Mobius primary source

Read `outputs/G112/sources/lichtman/Lichtman_Mobius_shifted_QJM3.tex`, *Averages of the Mobius function on shifted primes* (Jared Duker Lichtman). This is a particularly close near-match.

- Theorem `thm:pretend`: for `H=X^theta`, averages over shifts `h<=H` satisfy `sum_h |sum_{p<=X} f(p+h)|=o(H pi(X))` for nonpretentious f, including Mobius.
- Key Fourier theorem: after restricting Mobius to a **typical-factorization set** S, `sup_alpha int_0^X |sum_{x<=n<=x+H,n in S} mu(n)e(n alpha)| dx << HX/log^{A/5}X`.
- The conclusion is either averaged over h or for all but a very sparse exceptional set of h.

This is not a theorem for one prescribed Goldbach target N, and its selector S is a dense typical-factorization set, not the alpha0-rough or moving least-prime selector used by Route064/070.

## 3. Immediate hostile lessons before quantitative norm tests

- Complete Davenport cancellation cannot simply be inherited by a factorization-sensitive subsequence. Doing so would require an additional theorem.
- The current pointwise Vaughan prime bound plus separate norm control is structurally vulnerable to a power loss in binary fixed-target convolution.
- ABL/Wright/BC can become relevant only after a dispersion transformation that still has to preserve the signed `p,c` coefficient and the prescribed target. Route070/G126 already identifies that transformation as the missing interface.
- Lichtman's theorem demonstrates that very strong selector-compatible Mobius Fourier cancellation can be proved for a carefully engineered dense typical-factorization set, but the route to shifted primes explicitly uses averaging over the shift. It therefore does not settle G152's fixed N.

Further calculations below will quantify the first unavoidable loss for each proposed norm placement at subpower `alpha0` and isolate any dyadic/factor-depth ranges that nevertheless become `o(N/log N)`.

## 4. New proved lemma: long subpower-rough Möbius inherits Davenport uniformly in the phase

The first source-level question has a better answer than a blanket “selector destroys Davenport”. For the exact rough selector there is an elementary convolution which *does* transport the classical complete-Möbius estimate in the long-endpoint subpower regime.

Put

`rho_y(n)=mu(n) 1_{P^-(n)>y}`

and let `h_y(d)=1_{P^+(d)<=y}` be the indicator of `y`-smooth integers (`h_y(1)=1`). Euler factors give the exact Dirichlet-convolution identity

`rho_y = mu * h_y`.

Indeed, at a prime `l<=y`, `(1-X)(1-X)^(-1)=1`, so every positive `l`-power coefficient vanishes; at `l>y`, the local factor remains `1-X`, exactly the Möbius factor. A finite sanity check for `y=2,3,5,7`, `n<=100` passed.

Therefore

`S_y(X,theta):=sum_{n<=X} rho_y(n)e(theta n)`

satisfies exactly

`S_y(X,theta)=sum_{d<=X, P^+(d)<=y} sum_{m<=X/d} mu(m)e(theta d m)`.

Split at `d<=sqrt(X)`.

For `d<=sqrt(X)`, the inner length `M=X/d` has `log M >= (1/2)log X`, so Davenport, uniformly in the phase `theta d`, gives for every fixed `B`

`inner <<_B (X/d)(log X)^(-B)`.

The smooth harmonic mass obeys

`sum_{P^+(d)<=y}1/d = prod_{l<=y}(1-1/l)^(-1) << log(2y)`.

Hence the small-d contribution is

`<<_B X log(2y)/(log X)^B`.

For `d>sqrt(X)`, use the trivial inner bound `<=X/d`. With

`delta=1/(2 log(2y))`,

Rankin gives

`sum_{d>sqrt(X), P^+(d)<=y}1/d`
`<= X^(-delta/2) prod_{l<=y}(1-l^(-1+delta))^(-1)`.

Since `delta log y <=1/2`, one has `l^delta<=e^(1/2)` for `l<=y`, whence the Euler product is at most `(log(2y))^C` for an absolute `C`. Thus

`tail << X (log(2y))^C exp(- log X/(4 log(2y)))`.

Combining,

`sup_theta |S_y(X,theta)|`
`<<_B X log(2y)/(log X)^B`
`   + X(log(2y))^C exp(-log X/(4log(2y))).`   (4.1)

Now set

`L=log N`, `ell=loglog(3N)`, `alpha0=exp(ell^3)`.

Uniformly for `2<=y<=alpha0` and `log X asymp L`, the second term in (4.1) is

`X exp(-c L/ell^3) ell^{O(1)}`,

which beats every fixed power of `L^-1`, while the first term does so after choosing `B` larger than the requested exponent. Therefore, for every fixed `A>0`,

`boxed: sup_theta |sum_{n<=X} mu(n)1_{P^-(n)>y}e(theta n)| <<_A X/L^A`   (4.2)

uniformly for `y<=alpha0`, `log X asymp L`.

Consequences / exact scope:

1. **Squarefree restriction is redundant.** `mu(n)` already vanishes off squarefree integers.
2. **Moving least-prime threshold survives in the long range.** Taking `y=p` gives (4.2) uniformly for every prime `p<=alpha0`; the natural reflected length `X~N/p` still has `log X=L-o(L)`.
3. **Dyadic/interval endpoints survive.** Difference of two prefixes gives the same arbitrary-log estimate for long dyadic intervals; smooth endpoint weights follow by partial summation.
4. **The statement is not valid at arbitrary shallow rough depth.** If `X<=y`, the sum equals `1`; for `X=y^u` with fixed `u`, the rough harmonic analog has a nonzero Dickman regime. More decisively for the peeled outer coefficient, G131 proves that when `alpha<Q` and `2Q<alpha^2`, `lambda_0(q)` has dyadic mean `-(1+o(1))Q/log Q`. Thus (4.2) cannot be attached indiscriminately to every `q=pc` block after peeling.
5. **This is a corollary of complete Davenport, not a new deep exponential-sum theorem.** The new observation is that the exact rough selector is a convolution with the smooth-number indicator, and subpower `log y=ell^3` makes the long smooth tail exponentially negligible.

The literature check also matters for “strongest available”. Current unconditional sources continue to quote Davenport's `X(log X)^(-A)` for every fixed `A` as the best unconditional uniform-in-phase general bound for the complete integer Möbius exponential sum. Baker--Harman's power bound `X^(3/4+epsilon)` is conditional on GRH/zero-free hypotheses; Wei Zhang (Proc. AMS 2024) improves conditional exponents, not the unconditional uniform theorem. Thus no unconditional fixed power saving may be silently substituted below.

## 5. Exact direct fixed-N circle insertion: the selector-compatible Davenport gain is still too weak by a power

For one least-prime block, suppressing harmless interval cutoffs, write

`T_p(N)=sum_r rho_{y_p}(r) Lambda(N-pr)`

with `y_p=alpha0` in the clean unique-small-prime model or `y_p=p` in the canonical moving-threshold model. Its exact circle representation is

`T_p(N)=int_0^1 R_p(theta) S_Lambda(theta)e(-N theta)dtheta`,

where

`R_p(theta)=sum_r rho_{y_p}(r)e(pr theta)`

and

`S_Lambda(theta)=sum_{n<=N}Lambda(n)e(n theta)`

with the actual interval supports understood.

Parseval/PNT gives

`||S_Lambda||_2^2=sum_{n<=N}Lambda(n)^2 ~ N L`,

hence `||S_Lambda||_1<=||S_Lambda||_2 << (NL)^(1/2)`.

Even granting (4.2) with every remaining `Xi` selector preserved, one has

`||R_p||_infty <<_A (N/p)L^(-A)`.

Therefore

`|T_p| <<_A N^(3/2)/(p L^(A-1/2)).`   (5.1)

Relative to the required `N/L`, the first loss is a factor

`N^(1/2)/(p L^(A-3/2))`.

Since `p<=alpha0=N^{o(1)}`, no **fixed** Davenport exponent `A` can absorb this power loss uniformly in the allowed p-range. Choosing `A=A(N)` is illegal because Davenport's implied constant depends on the fixed A.

The same failure persists after legal p-averaging. For unit weights,

`sum_{p<=alpha0}1/p = loglog alpha0+O(1)=3log ell+O(1)`,

while for the `log p` stress weight

`sum_{p<=alpha0}(log p)/p << log alpha0=ell^3`.

Thus triangle-summing (4.2) over all p still gives an aggregate Fourier supremum `N L^{-A}` up to iterated-log factors, but pairing it with prime `L1` again produces `N^(3/2)` scale. The p-average costs only logs; it does not repair the missing `N^{-1/2}`.

This is the cleanest answer to the task's “sup-Möbius x L1-prime” test: **the first unavoidable loss is a square-root power of N, not a missing logarithm.**

## 6. L2 placements and the precise subpower density budget

For a p-rough squarefree sequence of length `X`, the standard upper-bound sieve gives

`sum_{n<=X} mu(n)^2 1_{P^-(n)>y} << X/log y`

uniformly in the present subpower range. Therefore

`||R_p||_2 << (N/(p log y_p))^(1/2)`.

### 6.1 L2 x L2 for one p

In the clean `y_p=alpha0` model,

`|T_p| <= ||R_p||_2||S_Lambda||_2`
`<< N p^(-1/2) (L/log alpha0)^(1/2)`
`= N p^(-1/2) L^(1/2)/ell^(3/2).`   (6.1)

This is `o(N/L)` only if

`p log alpha0 >> L^3`, i.e.
`p >> L^3/ell^3`.   (6.2)

So a **single sufficiently large p** is genuinely controlled by the crude L2 pairing. This is a real but extremely sparse range.

For the canonical moving threshold `y_p=p`, the corresponding condition is

`p log p >> L^3`.   (6.3)

Again individual large p can qualify because `alpha0` exceeds every power of L.

### 6.2 Why no natural dyadic p-band is controlled

For a set `E` of clean least primes, supports `m=pr` are disjoint because p is the unique small prime. Hence

`||sum_{p in E} R_p||_2^2`
`<< (N/log alpha0) sum_{p in E}1/p`.   (6.4)

The L2 x L2 target `o(N/L)` therefore requires

`sum_{p in E}1/p = o(log alpha0/L^3)=o(ell^3/L^3).`   (6.5)

A dyadic prime shell `P<p<=2P` has reciprocal mass `asymp 1/log P`; since `log P<=ell^3`, this is vastly larger than `ell^3/L^3`. Equivalently the dyadic-shell bound is

`N sqrt(L/(log alpha0 log P))`,   (6.6)

and would need `log alpha0 log P >> L^3`, impossible because the left side is at most `ell^6`.

Thus the apparent single-p gain (6.2) disappears as soon as one takes a full natural p shell. Only sets with vanishingly tiny reciprocal-prime mass satisfy (6.5).

For the canonical moving threshold,

`||sum_{p in E}R_p||_2^2 << N sum_{p in E}1/(p log p).`   (6.7)

Over all p this sum is bounded away from zero (small p dominate), so the global L2 x L2 estimate is simply `<<N sqrt L`, a factor `L^(3/2)` above the target. A dyadic shell gives `<<N sqrt L/log P`, still never `o(N/L)` for `P<=alpha0` because `log P<=ell^3=o(L^(3/2))`.

### 6.3 L2 rough x prime minor supremum

Vaughan's pointwise estimate at `|theta-a/q|<q^-2` is

`|S_Lambda(theta)| << (N q^(-1/2)+N^(4/5)+(Nq)^(1/2))L^4`.

For the **standard polylogarithmic major/minor split** used in G151, the worst minor denominators begin at `q>R=L^K`. Dirichlet approximation then leaves a near-major term of size `N/L^{K/2-O(1)}`. For every fixed K this is asymptotically larger than `N^(4/5)`; logarithms do not beat `N^(1/5)`. Pairing that true worst-case minor supremum with `||R||_2` therefore has essentially the same `N^(1/2)` power loss as the crude binary norm estimate.

Even in the **optimistic deep-minor subrange** where both rational-denominator terms are forced down to the `N^(4/5)L^4` floor, the method still fails. For one clean p,

`int_deep-minor |R_p S_Lambda|`
`<< N^(4/5)L^4 (N/(p log alpha0))^(1/2)`
`=N^(13/10)p^(-1/2)L^4/ell^(3/2).`   (6.8)

Relative to `N/L`, this loses `N^(3/10-o(1))`; subpower p cannot remove it uniformly.

For the aggregate clean p-family, using (6.4) with all p, the same optimistic deep-minor calculation gives

`<< N^(13/10)L^4 sqrt(loglog alpha0/log alpha0)`.   (6.9)

Thus the requested `L2 x sup-minor-prime` placement fails twice over: the actual polylog-minor boundary has a square-root-type power loss, and even after granting the smaller `N^(4/5)` deep-minor floor one still loses `N^(3/10-o(1))`. The canonical moving-threshold family is no better (`||R||_2<<sqrt N`).

## 7. Bilinear Vaughan before Cauchy: small Type I is controlled, Type II is exactly the old fixed-target obstruction

Apply Vaughan/Heath--Brown to the reflected prime before any large Cauchy. Route070/G126's exact algebra gives

`ab+pr=N`

before the quotient-prime peel, and

`ab+pcd=N`

after the exact peel

`mu(r)=-(1/log r)sum_{cd=r}mu(c)Lambda(d)`.

There is one genuinely controlled classical portion:

- if a Vaughan Type-I divisor/modulus is at most `(log N)^B`, fixing it turns the r-variable into a rough-Möbius sum in a logarithmic modulus;
- G131's rough-Möbius Siegel--Walfisz lemma supplies arbitrary-log error there;
- the local mean is itself arbitrary-log small in the present long rough range by (4.2) at theta=0;
- summing a fixed logarithmic number/range of Type-I coefficients and all p harmonic losses is absorbable by choosing the SW/Davenport exponent larger.

Thus **logarithmic-modulus Type-I pieces are not the remaining barrier**.

What does not follow is a power-range Type-I theorem by naive Fourier completion: an AP indicator uses `a` additive characters, and the uniform phase estimate (4.2) only returns an error `X/L^A` per modulus, not `X/(aL^A)`. Summing `a` through a power or through `alpha0=e^{ell^3}` cannot be absorbed by any fixed A. One would need a genuine average-modulus theorem, not merely Davenport.

More importantly, every balanced Vaughan Type-II block retains two long variables and the exact fixed target

`ab+pcd=N`.

At `p<=alpha0=N^{o(1)}`, the relation `pcd~N` in the relevant complement range means the p-factor is negligible in the exponent budget: the remaining `c,d` product is still `N^{1-o(1)}`. Existing Bettin--Chandee/DFI and Assing--Blomer--Li estimates become available only after completion/dispersion has produced reciprocal/Kloosterman phases; Wright's product-AP results remove the displayed prime quotient. Performing the outer `q=pc` Cauchy before that step squares away the `mu(c)` sign, exactly the operation Route070 forbids.

The subpower cutoff therefore removes some classical Type-I bookkeeping but **does not turn the Type-II fixed-target equation into a theorem already present in the literature**.

## 8. Legal c,d hyperbolic recombination: major yes, minor no new norm gain

G150 completed while G152 was running and was read in full. It proves, with the necessary large-endpoint quantifier, that after complete c,d hyperbolic recombination the peeled rough-Möbius **major main** is `O_A(N/L^A)` at alpha0. The exact denominator can be retained because with product `y=pcd`, `1/log(cd)=1/log(y/p)` is c-independent. The c=1 term is essential to the zero normalization.

This is a genuine subpower breakthrough for the major, and G152 grants it.

For the same physical frequency, however, full quotient-prime recombination obeys exactly

`sum_{cd=r} mu(c)Lambda(d)/log r = -mu(r)`

(on the squarefree support, with the global outer sign as in Route070). Thus for the **minor/pre-Cauchy coefficient** there are only two legal options:

1. recombine c,d fully, in which case one is back to the direct rough-Möbius correlation of Sections 5--6 and the norm barriers above; or
2. keep c,d split to seek dispersion, in which case one must preserve the signed c-sum through the new theorem and may not count “Möbius cancellation in c” and “prime cancellation in d” as two independent gains.

This is the exact no-double-counting certificate requested in Task 2/3. G150's major cancellation does not contradict it because the major archimedean kernel produces the special harmonic `mu(c)/c` cumulative coefficient; the same-frequency arithmetic peel itself remains norm-preserving.

## 9. Smallest remaining support pattern

After removing the G150 full hyperbolic major and the logarithmic Type-I pieces, the obstruction already occurs at the lowest quotient-prime depth.

The adverse endpoint `c=1` gives

`- sum_{p<=alpha0} omega_p sum_d [Lambda(d)/log d] Lambda(N-pd) * selectors`.   (9.1)

For any fixed **odd** least prime p (p=3 is the first genuine parity case), a macroscopic d-range in (9.1) is a pointwise two-prime linear correlation

`sum_d Lambda(d)Lambda(N-pd)/log d`.   (9.2)

This is a binary simultaneous-prime problem at one prescribed N. The special p=2 slice is parity-degenerate (for odd prime d, `N-2d` is even and prime only at the tiny prime-power boundary), but fixed odd p remain.

This support pattern is important strategically:

- it has `p=N^0`, so merely promoting the cutoff to `p<=N^{o(1)}` cannot remove it;
- the prime quotient d and the reflected prime are both long;
- an upper sieve gives the natural N/L-scale envelope after the peel normalization, not the required signed o(N/L) pointwise remainder;
- Lichtman's primary shifted-prime Möbius theorem is a close analogue but proves average/almost-all-shift results, not the one prescribed growing target N.

The c=1 endpoint cannot be estimated and deleted independently at major level: G150's zero uses c=1 together with the full rough c-tail. Hence the actual missing theorem must retain the cross-c recombination of the **minor remainder**, even though (9.2) exhibits the smallest local geometry contained inside it.

G144/G145 separately show that certain prime-only c boxes at fixed power are absolutely o(N/L) by a two-linear-form upper sieve. Those favorable cells are not the global obstruction. The first one-sided adverse layers are c=1 and even-parity composite c, exactly as G145/G146 report.

## 10. What subpower genuinely unlocks — and what it does not

Subpower `alpha0=e^{ell^3}` unlocks three real things:

1. G150's full large-endpoint rough-harmonic major cancellation, which is false at fixed power because the Dickman depth stays finite.
2. The selector-compatible uniform Davenport lemma (4.2) for long alpha0-rough or moving-p rough Möbius sums.
3. Classical logarithmic Type-I/AP pieces with enough spare logarithms.

It does **not** unlock:

- a fixed power saving for the Möbius Fourier supremum; the best unconditional uniform theorem remains log-power only;
- a binary norm pairing capable of turning that log saving into o(N/L); Sections 5--6 lose N^(1/2) or N^(3/10);
- a natural dyadic p-band controlled by L2 density; the number of primes exactly destroys the single-p length gain;
- a theorem for the balanced `ab+pcd=N` Type-II packet before q-Cauchy;
- sectorwise use of Route080. The alpha0-to-N^(1/3) bridge is whole-physical-packet only, so no c/Omega/least-prime piece may be transported independently.

Thus the exact barrier after the subpower improvements is no longer “does rough Möbius itself have Fourier cancellation?” It does. The barrier is **using it jointly with the reflected prime at one prescribed binary target without a norm/dispersion step that destroys the least-prime sign or whole-packet cancellation.**

## 11. Weakest remaining new theorem after all classical removals

A parent-safe theorem target can now be narrower than Route070's original generic formulation.

For every fixed even N, alpha0 as above, and every remaining Vaughan Type-II/product shell, let `E_q^{II}(N;D,t)` denote the exact reflected block after:

- subtracting/recombining the explicit major whose full c-hyperbolic sum is controlled by G150;
- removing logarithmic-modulus Type-I pieces handled by rough SW/Davenport;
- retaining the prime quotient d, squarefree/rough/gcd/moving-endpoint selectors and all Vaughan coefficients;
- retaining t=0 (or avoiding Mellin entirely in product coordinates).

Then the minimal missing assertion is

`boxed: sum_{q~Q} lambda_t(q) E_q^{II}(N;D,t) = o(N/L)`   (11.1)

**after summing the required dyadic/Vaughan blocks**, uniformly for the one prescribed N, where

`lambda_t(q)=-omega_{P^-(q)}mu(q)(q/P^-(q))^{-t}1_{P^-(q)<=alpha0}`

on canonical squarefree support.

Crucial hypotheses are not optional:

- the q=pc sum must occur before any Cauchy that turns mu(c) into square weights;
- the explicit main/diagonal must be retained until the full c-hyperbolic recombination (c=1 included);
- no well-factorability assumption may be imposed on lambda_t (G131 refutes it);
- the theorem must include the shallow q ranges where lambda_0 itself has a large mean; only the **main-subtracted fixed-target correlation** is asserted small;
- if used to close the full centered Route064 packet, its organization must remain compatible with Route080's whole physical `W_high/-log p` and multiple-small-prime cross-sector cancellation.

Equivalently, without Mellin, it is enough to prove for the remaining balanced blocks of

`sum_{ab+pcd=N} omega_p alpha_a beta_b mu(c)Lambda(d) Xi/log(cd)`

that after the G150 major and already-controlled Type-I pieces are removed, the joint p,c,d remainder is `o(N/L)`, with no absolute value taken in p or c first.

This is weaker than an arbitrary-coefficient dispersion theorem, weaker than a power-range pointwise SW theorem, and narrower than solving every c-layer separately. It is nonetheless genuinely new: none of the audited Davenport/Vaughan/BC/Wright/ABL/Lichtman inputs states it.

## 12. Interim hostile verdict

- complete Möbius Davenport `sup_theta << X log^{-A}X`: **literature / strongest audited unconditional uniform form**;
- squarefree selector: **exactly harmless**;
- long alpha0-rough selector and moving threshold `P^->p<=alpha0`: **proved lemma, arbitrary-log uniform theta via smooth convolution + Davenport**;
- same claim at arbitrary shallow rough depth/q scale: **false / refuted by endpoint and G131 large-mean examples**;
- sup-Möbius x L1-prime closure: **refuted as a method; N^(1/2-o(1)) power loss**;
- L2 x prime-minor-sup closure: **refuted as a method; N^(3/10-o(1)) power loss**;
- single sufficiently large p by L2 x L2: **controlled**, but only sparse prime sets satisfy the aggregate reciprocal-mass threshold;
- any natural dyadic p-shell by L2 x L2: **not controlled**;
- logarithmic Vaughan Type I: **controlled to arbitrary logs**;
- balanced Type II before q-Cauchy: **open**;
- full c,d hyperbolic major at alpha0: **controlled by newly read G150**;
- same-frequency c,d recombination as an extra minor cancellation: **refuted; it reconstructs mu(r)**;
- smallest genuine support obstruction: **c=1 with fixed odd p and two long prime forms, embedded in the cross-c minor packet**;
- existing modern dispersion theorem becomes applicable solely because p=N^{o(1)}: **no audited match**;
- Goldbach conjecture: **open**.

## 13. Late mandatory sibling G151: full centered major is now gone, so the logically weakest target is even narrower

G151 completed after the first G152 source pass. I re-checked availability, then read its full RESULT and TRACE before finalizing G152.

G151 proves an exact whole-packet recombination, not a sectorwise estimate. With `alpha0=exp(ell^3)`, it obtains in its task-authorized local-main formulation

`E_triangle(N;alpha0)`
`= r_minor(N) + S(N) C_{mu,minor}(N) + O_A(N/L^A)`,   (13.1)

where

`C_{mu,minor}(N)=int_minor S_Lambda(theta)S_mu(theta)e(-Ntheta)dtheta`.

The ingredients are:

- the exact low/high divisor identity `R_sf=S1(alpha)+P(alpha)`;
- the audited subpower evaluation `S1(alpha0)=S(N)N+O_A(N/L^A)`;
- the classical prime-prime Goldbach major `S(N)N+O_A(N/L^A)`;
- Davenport on the complete Möbius polynomial over the polylogarithmic major set.

Consequently the **entire centered local major**, including physical `W_high/-log p`, multiple-small-prime boundaries, and the peeled rough core, is `O_A(N/L^A)` after complete whole-packet recombination. This strictly sharpens the interim G152 statement which only invoked G150 for the peeled major.

This late input changes the hierarchy of missing theorems but not any norm calculation:

1. Sections 4--6 still show that even complete/rough Davenport cannot bound the surviving Möbius minor separately at the required scale by a binary norm placement.
2. The ordinary prime-prime minor `r_minor(N)` cannot be bounded separately either without essentially solving binary Goldbach.
3. Therefore the two minor pieces in (13.1) **must stay coupled**. An argument proving the Route070 Möbius minor alone `o(N/L)` would be stronger than the logically minimal requirement and could destroy precisely the whole-packet cross-sector cancellation highlighted by Route080/G148/G151.

Accordingly, the globally weakest post-G151 target is

`boxed: r_minor(N)+S(N) C_{mu,minor}(N)=o(N/L)`   (13.2)

uniformly for every sufficiently large even N, or the even weaker Route006 one-sided lower-bound form recorded by G151. Neither is proved.

The Route070 main-subtracted signed Type-II statement (11.1) remains valuable only as a **theorem-facing sufficient interface**: it is a possible way to control the Möbius/pre-Cauchy component while preserving `mu(c)`, but for a truly minimal closure theorem it must be coupled with the physical/minor coordinate so that the full sum equals (13.2). It must not be advertised as the unique or logically weakest remaining theorem.

The local `c=1`, fixed odd p two-prime pattern from Section 9 remains the smallest diagnostic support contained in the Route070 coordinate, but G151 reinforces that it cannot be paid independently: its major and potentially its minor must be allowed to cancel against other physical/c layers before absolute values.

## 14. Provenance hashes recorded during G152

- `00_RESEARCH_PROTOCOL.md`: `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- `tasks/G152.md`: `89DC5ED2DE5AF5542FD76088E507801BE914A97F995755444B205502A09A0259`
- Route070: `76B254D71C7012782D40CC8ECB8E776BAE93CC77421C4C1999AEB94C40900968`
- Route081: `ECCE2D970CFC6F5DB453CC717AD392F973CEA602DE624A64BFB5F6DE6CA7BA43`
- G150 RESULT at read time: `912E975D116AA0BCAFD71A74C4695A21F9A141D9DBA7DA86F90357CC3165B003`
- Matomaki--Radziwill--Tao cached source: `B2149E24446E3DC653BB646B25D44E2C7C955FD8B3BA1A9B720FA9166CA95C6E`
- Bettin--Chandee primary TeX: `6DF1439B3E777A73D62134B432490B55BB6210CDFECC280FD6C07D09803C039E`
- Assing--Blomer--Li primary TeX: `5805686CB7BF581FF50DC8BA02893F41D91DE3876DF944AA01827421C3B53A7F`
- Wright 2026 primary TeX: `C6A06C2815985F94BB9EAFDAC9CD02242ACED193CF3DD6FA7073BD679DB28D7F`
- Lichtman shifted-primes primary TeX: `034E3F3A69D4A0F9C15F8746C13992C9AA55AB5EA379680ED892573E778CB526`

Davenport's OUP page was bibliographically checked; the primary PDF is subscription-blocked in this environment, a limitation also independently recorded by G151. Modern sources explicitly quote the same uniform theorem and describe it as the best unconditional general bound. Vaughan's 1977 author-hosted primary scan was fetched in memory but is image-only; the exact theorem was cross-checked against the cached current Goldbach source rather than OCRed.


## 15. Final verification, frozen hash, and durable completion

- Output scope: `outputs/G152/` contains only `RESULT.md` and `TRACE.md`.
- UTF-8 integrity: both files contain no U+FFFD replacement characters and no NUL bytes.
- Placeholder scan: no `TODO` or `PENDING` markers.
- `git diff --check -- outputs/G152` reported no whitespace errors.
- No Lean/lake command was run. No push was performed.
- `RESULT.md` was frozen before durable completion.
- Frozen `RESULT.md` SHA-256, independently matched by PowerShell and Python:
  `B6ACD16CDFEC614977427F9343D399354B513EF72424EA06F6D4018146C52981`.
- LWS `child-complete` accepted completion ref
  `sha256:B6ACD16CDFEC614977427F9343D399354B513EF72424EA06F6D4018146C52981`.
- Durable child status returned by `child-complete`: `completed`.
- Generation: `1`; protocol revision: `4`; legacy state: `COMPLETED`.

Final parent-safe mathematical status: the promoted subpower cutoff makes the long rough-Möbius Fourier selector arbitrary-logarithmically cancellative and removes the whole local major after G150/G151 recombination, but every natural separated fixed-target minor norm placement still loses a power of `N`. The surviving global obstruction is the coupled minor/pre-Cauchy binary correlation; Goldbach remains open.
