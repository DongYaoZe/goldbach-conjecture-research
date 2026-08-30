# G36 RESULT — audit of Huang–Li wedge repair and Cantarini Theorem 7

Date: 2026-08-28

## Required verdicts

**Repair verdict:** `repair_valid_on_sections_5_8`

**Cantarini-proof verdict:** `wedge_not_justified_from_stated_inputs`

The first verdict is for the Huang–Li repair under their **full ordinary Elliott–Halberstam hypothesis containing `max_{y<=N}`**, with fixed `0<theta<1`. It is not an unconditional Goldbach claim. The second verdict concerns completeness of the displayed proof of Cantarini Theorem 7 as currently available, not the truth or falsity of its conclusion.

## 1. Wedge main term

Starting from
\[
W_\alpha(N)=\sum_{d\le\alpha}\mu(d)\log(1/d)
\sum_{k<K}\mu^2(dk)\Lambda(N-dk),
\qquad K=(N-1)/\alpha,
\]
the identity `mu^2(dk)=sum_{b^2|dk} mu(b)` gives exactly
\[
W_\alpha(N)=\sum_{d\le\alpha}\mu(d)\log(1/d)
\sum_{b<\sqrt N}\mu(b)
\sum_{N-dK<n<N\atop n\equiv N\pmod{[b^2,d]}}\Lambda(n).
\]
For `q=[b^2,d]` and `(q,N)=1`, the prime count over this terminal interval equals
\[
\frac{dK}{\phi(q)}+E(N^-;q,N)-E((N-dK)^+;q,N)
\]
up to an endpoint/floor correction of one unit. Summed over `d<=N^theta` and `b<=B=polylog(N)`, the endpoint correction is `N^theta polylog(N)`, negligible compared with `N/log^A N` for fixed `theta<1`.

Hence the main term used in Section 5,
\[
M_W=K\sum_{d\le\alpha}\mu(d)\log(1/d)d
\sum_{b\le B,(bd,N)=1}\frac{\mu(b)}{\phi([b^2,d])},
\]
is correct.

## 2. Extending `b<=B` to infinity with the extra `dK`

The extension error is bounded by `K log N` times
\[
T(B,\alpha)=\sum_{d\le\alpha}\frac d{\phi(d)}
\sum_{b>B}\frac{(b,d)}{b\phi(b)}.
\]
Using `(b,d)=sum_{r|(b,d)}phi(r)`, putting `d=rd_1`, `b=rb_1`, and using `phi(rs)>=phi(r)phi(s)`,
\[
T(B,\alpha)
\ll\sum_{r\le\alpha}\frac1{\phi(r)}
\left(\sum_{d_1\le\alpha/r}\frac{d_1}{\phi(d_1)}\right)
\left(\sum_{b_1>B/r}\frac1{b_1\phi(b_1)}\right).
\]
The standard bounds
\[
\sum_{m\le X}\frac m{\phi(m)}\ll X,
\qquad
\sum_{m>Y}\frac1{m\phi(m)}\ll\min(1,Y^{-1}),
\qquad
\sum_{r\le X}\frac1{\phi(r)}\ll\log(2X)
\]
give
\[
T(B,\alpha)\ll\frac{\alpha\log(2\alpha)}B.
\]
Thus
\[
K\log N\,T(B,\alpha)
\ll\frac{N(\log N)^2}{B}.
\]
With Huang–Li's `B=(log N)^(A+4)` this is smaller than `N/log^A N` by spare logarithmic powers. The extra wedge factor `dK` is therefore fully accounted for and does not require a stronger EH level.

## 3. Euler-product coefficient

For `(d,N)=1`, after the infinite `b` extension the local factor is
\[
1-\frac{\phi((p,d))}{p(p-1)}\qquad(p\nmid N).
\]
If `p` does not divide `d`, this is the local factor of
\[
\mathcal A(N)=\prod_{p\nmid N,p>2}\left(1-\frac1{p(p-1)}\right).
\]
If `p|d`, the ratio to that baseline local factor is
\[
\frac{1-1/p}{1-1/[p(p-1)]}
=\frac{(p-1)^2}{p^2-p-1}=g_N(p).
\]
Therefore the coefficient is exactly `mathcal A(N) g_N(d)`. Section 5 equation W9 is correct.

## 4. Huang–Li Lemma 2 and Abel summation

Let
\[
a_N(d)=1_{(d,N)=1}\frac{\mu(d)\log(1/d)g_N(d)}{\phi(d)},
\qquad A_N(x)=\sum_{d\le x}a_N(d),
\]
and put `R=N^theta`, `R_0=R^(1/2)`. On `R_0<=t<=R`,
\[
\log N\le(2/\theta)\log t,
\]
so Huang–Li Lemma 2 applies uniformly in `N` for each **fixed** `theta>0`. Inspection of their proof shows that its `exp((log N)^(1/4))` factor is absorbed uniformly on this range into the zero-free-region exponential, giving some `c_theta>0` with
\[
\mathcal A(N)A_N(t)=\mathfrak S(N)+O_\theta(e^{-c_\theta\sqrt{\log t}}).
\]
No uniformity as `theta->0` is asserted or needed by the fixed-`theta` theorem.

Partial summation gives
\[
\sum_{d\le R}d a_N(d)=R A_N(R)-\int_1^R A_N(t)\,dt.
\]
The constant main term cancels over `[R_0,R]` except for the boundary `mathfrak S(N)R_0`. Huang–Li's own proof gives
\[
|a_N(d)|\ll(\log d)^2/d,
\]
so the correct crude small-range estimate is
\[
A_N(t)=O((\log(2t))^3),
\qquad
\int_1^{R_0}|A_N(t)|dt\ll R_0(\log R)^3.
\]
Thus the earlier `log^2` wording in Section 6 is one logarithm too optimistic; the later synthesis self-audit already corrects it. Since `mathfrak S(N)<<log log(3N)` and `mathcal A(N)` is uniformly bounded below by a positive convergent Euler product,
\[
\mathcal A(N)\sum_{d\le R}d a_N(d)
\ll_\theta R e^{-c'_\theta\sqrt{\log R}}
+R^{1/2}\operatorname{polylog}(N).
\]
Multiplication by `K<N/R` yields
\[
K\mathcal A(N)\sum_{d\le R}d a_N(d)
=O_{A,\theta}(N/\log^A N)
\]
for every fixed `A` and `theta>0`.

Therefore the wedge main term satisfies
\[
M_W=O_{A,\theta}(N/\log^A N).
\]
Together with the ordinary-EH interval discrepancy and the harmless `b>B` / noncoprime tails, this establishes the claimed
\[
W_\alpha(N)=O_{A,\theta}(N/\log^A N)
\]
under Huang–Li's stated full ordinary-EH input (with the same logarithmic modulus slack as their proof).

## 5. Cantarini Theorem 7

The current primary source is arXiv:2607.09110v1 (10 Jul 2026). Theorem 7 assumes a classical **endpoint-only diagonal** bound
\[
\sum_{q\le N^\theta\log^C N,(q,N)=1}
\left|\sum_{n<N,n\equiv N(q)}\Lambda(n)-\frac N{\phi(q)}\right|
\ll_A N/\log^A N,
\]
and endpoint diagonal `dEH_{mu,log}`. Its proof then explicitly says `Continuing to follow [13]` and inserts the same rectangular `S_2=S_3-S_4+...` decomposition.

The exact missing wedge, however, requires lower-endpoint discrepancies
\[
E(N-dK;[b^2,d],N)
\]
with a target varying with `d`. The endpoint hypothesis controls `E(N;q,N)` only. Applying the diagonal statement separately at different targets does not give the needed summed estimate, and rewriting the wedge as a combination of the twisted `mu` and `mu log` sums merely turns it into a **short terminal segment** of those sums; endpoint-only `dEH_{mu,log}` still does not control that terminal segment.

No alternative identity eliminating the lower endpoint was found. Accordingly, for general fixed `0<theta<1`, Cantarini's displayed proof has an unresolved wedge-control step.

There is one limited repair: for fixed `theta<1/2`, the required modulus range `N^theta polylog(N)` lies inside the unconditional Bombieri–Vinogradov range for large `N`, so the standard max-`y` theorem can control the wedge. This uses an independent unconditional input, not the endpoint-only diagonal hypothesis, and does not repair the stated general-`theta` theorem.

## 6. Additional independent issue in Cantarini v1

Theorem 7 states `C>0` fixed, but its proof chooses
\[
B=(\log N)^{A+4},\qquad \alpha B^2=N^\theta(\log N)^{2A+8},
\]
and applies (2.1) in that range. Therefore a requested final logarithmic saving exponent `A` requires at least `C>=2A+8` (up to harmless slack), just as Huang–Li explicitly parameterize their ordinary-EH assumption. One fixed finite `C` does not support the displayed `O_A(N/log^A N)` for arbitrarily large `A` by this proof.

This is separate from the wedge issue: repairing the `C`/`A` quantifiers would still not supply the moving lower endpoint for `theta>=1/2`.

## 7. Weaker sufficient additional wedge hypotheses

Full max-`y` EH is stronger than necessary. Let
\[
q_{b,d}=[b^2,d],\qquad Y_d=\lfloor N-dK\rfloor.
\]
A nearly minimal tailored sufficient assumption is the signed scalar bound
\[
\left|
\sum_{d\le\alpha,(d,N)=1}\mu(d)\log(1/d)
\sum_{b\le B,(bd,N)=1}\mu(b)E(Y_d;q_{b,d},N)
\right|
\ll_{A,\theta}\frac N{\log^A N}.
\tag{SW-signed}
\]
Together with the endpoint diagonal hypothesis for the upper endpoint, the already-audited main term, and the tails, `(SW-signed)` closes the wedge.

A more robust but stronger specialized hypothesis is
\[
\sum_{d\le\alpha,(d,N)=1}\log(2d)
\sum_{b\le B,(bd,N)=1}
|E(Y_d;[b^2,d],N)|
\ll_{A,\theta}\frac N{\log^A N}.
\tag{SW-abs}
\]
It still asks only for the special residue `N` and the special moving endpoints forced by the wedge—no `max_y` and no maximum over residue classes.

## 8. Update/correction search

As of the 2026-08-28 audit:

- Huang–Li arXiv:2005.03811 is still v2, last revised 2022-08-28; the current v2 still contains the triangular-to-rectangular transition at equation (18).
- Cantarini arXiv:2607.09110 is still exposed as v1 dated 2026-07-10.
- Targeted searches for a correction, erratum, or newer arXiv version for either issue found none.

The detailed derivations, source checks, failed lookup, and side findings are recorded in `outputs/G36/TRACE.md`.
