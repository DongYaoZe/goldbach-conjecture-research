# G244 RESULT — theorem search outside the Baker polygon

Date: 2026-08-30
Durable child: `goldbach-g244-260830`
Logical session: `s_85a4b0054868e3d3167d4792`
Status: **NO NEW LEGAL THEOREM ATTACHMENT FOUND. Goldbach remains OPEN.**

## 1. Exact residual region

Grant Route115 provisionally.  In the central giant-boundary block put
\[
17/33<t_i<9/17,\qquad T=\max(t_1,t_2),\qquad S=\min(t_1,t_2).
\]
The ratio satisfies
\[
\frac ST>\frac{17/33}{9/17}=\frac{289}{297}>\frac67.
\]
Baker 2012, Theorem 2 gives the two family-restored exponents
\[
B_1=\frac{11}{10}T+\frac45S,\qquad
B_2=T+\frac{11}{12}S.
\]
Since
\[
B_2-B_1=\frac{7S-6T}{60}>0,
\]
`B_2` is binding everywhere in this corridor.  Thus Route115's Baker region reduces exactly to
\[
\boxed{T+\frac{11}{12}S<1},
\]
and the G244 complement is
\[
\boxed{17/33<S\le T<9/17,\qquad T+\frac{11}{12}S\ge1.}
\]
On the diagonal the frontier is `T=S=12/23`; at `S=17/33` it is `T=209/396`, only `1/612` left of `9/17`.

## 2. Direct prime-reciprocal theorems: exact polygons

No audited direct theorem reaches the complement.

### Changa–Korolev 2020 (arbitrary modulus)

Their Theorem 1 applies for `q^{1/2+eps} <= X <= q^{3/2}`.  Since `S/T>289/297>12/13`, the relevant branch is
\[
T_q(X)\ll X^{15/16}q^{o(1)}.
\]
Restoring the complete outer `q\asymp N^T` family costs
\[
K_{CK}=T+\frac{15}{16}S.
\]
But
\[
K_{CK}-B_2=\frac{S}{48}>0.
\]
Hence this later arbitrary-modulus prime-Kloosterman refinement is strictly weaker than Baker's complete-modulus average throughout G244.

### Korolev 2018/2019 composite-modulus homogeneous bound

The directly relevant homogeneous estimate
\[
W_q(a;X)\ll X^{32/37}q^{7/74+o(1)}
\]
is valid in our range (`X>q^{7/10+eps}`).  After restoring the outer family it gives
\[
K_{Kor}=\frac{81}{74}T+\frac{64}{74}S,
\]
with
\[
K_{Kor}-B_2=\frac{42T-23S}{444}>0.
\]
So it also cannot enter the Baker complement.

### Fouvry–Shparlinski / Garaev

The averaged Fouvry–Shparlinski terms become
\[
F_1=\frac{13}{10}T+\frac35S,\qquad
F_2=\frac{13}{12}T+\frac56S,
\]
and
\[
F_1-B_1=\frac{T-S}{5}\ge0,\qquad
F_2-B_2=\frac{T-S}{12}\ge0.
\]
Their pointwise/Garaev terms, after restoring the outer family, are
\[
T+\frac{15}{16}S,\qquad \frac54T+\frac23S,
\]
which exceed `B_2` respectively by `S/48` and `(T-S)/4`.

### Fouvry–Kowalski–Michel prime trace functions

Even on the `m=1` prime-modulus subfamily, the strongest relevant pointwise trace-prime estimate in this normalization gives, after restoring the outer prime family,
\[
K_{FKM}=\frac98T+\frac56S,
\]
so
\[
K_{FKM}-B_2=\frac{3T-2S}{24}>0.
\]
For `m>1`, the theorem is not directly a theorem modulo `pm` in any case.

## 3. DFI / Bettin–Chandee / Wright dispersion interfaces

The direct Bettin–Chandee Route088 polygon in the ordered half-plane is
\[
\boxed{19T+14S<17}.
\]
At the lower corner it is already equality:
\[
(19+14)\frac{17}{33}=17,
\]
so it has no intersection with the open central corridor.  The older Deng/DFI-style reciprocal polygon is also absent; in particular `4T+6S<5` already fails at the lower corner.

Wright 2026's fixed-factor improvement does not change this.  Its first progression regime requires a genuinely very short convolution variable; even optimistically using the shortest macroscopic Route106 side `N^{1-T}`, the allowed exponent
\[
\frac{17}{28}-\frac{33}{28}T
\]
is `0` at `T=17/33` and negative to the right, while `1-T>0`.  Its alternative modulus regime requires
\[
T\le\frac{45}{89}<\frac{17}{33}.
\]
The older Fouvry–Radziwill analogue similarly has first-regime exponent `17/36-11T/12`, equal to `0` at `17/33`, and its alternate modulus cutoff `53/105<17/33`.  Thus neither dispersion theorem attaches in G244.

## 4. 2025–2026 spectral / general-modulus Kloosterman advances

Milićević–Qin–Wu 2025, Pascadi 2025, and Blomer–Pascadi 2026 are major improvements for **bilinear forms of classical Kloosterman sums**.  They do not directly estimate the pre-Cauchy prime-reciprocal family
\[
\sum_{r\ \mathrm{prime}} e_q(A\bar r)
\]
with the complete outer near-prime family `q=pm`.

The arithmetic mismatch is especially sharp for Pascadi 2025: the strongest `c^{-1/12}` critical-range saving is obtained for favorable composite factorization such as two comparable primes, whereas `q=p m` with `m=N^{o(1)}` is precisely a near-prime modulus.

As a deliberately over-generous stress test, suppose Blomer–Pascadi 2026 could be transferred **losslessly** through a balanced Heath–Brown decomposition of the prime variable.  Writing `r=S/T`, their first balanced term gives at best the relative saving
\[
\delta_{BP}(r)=\frac{14r-13}{32}.
\]
After restoring the outer modulus family the exponent would still be
\[
K_{BP}^{\mathrm{optimistic}}
=T+S-\delta_{BP}(S/T)T
=\frac{45}{32}T+\frac{9}{16}S.
\]
Its putative polygon is `45T+18S<32`, but at the lower corner
\[
(45+18)\frac{17}{33}=\frac{1071}{33}>32.
\]
So even this non-rigorous, lossless transfer fantasy would not enter the central block.  The actual theorem has the more basic interface mismatch above.

Pascadi 2025's `5/8` prime-distribution theorem and Maynard's well-factorable theorems require triply/well-factorable modulus weights.  The selector `q=pm`, `p\asymp N^T`, `m\le N^{o(1)}`, has no medium divisors and is not such a weight.  Stadlmann-style smooth-modulus results also fail because `P^+(q)=p=N^{T+o(1)}`.  Zheng 2025 simultaneous-AP results still require a well-factorable slot and do not directly represent the reciprocal phase.  Modern Kuznetsov/exceptional-spectrum large sieves therefore do not supply a legal pre-Cauchy attachment here.

## 5. The subpower cofactor cannot move a fixed-power polygon

For `(p,m)=1`, CRT gives
\[
e_{pm}(A\bar r)
=e_p(A\bar m\,\bar r)\,e_m(A\bar p\,\bar r).
\]
The cofactor range is only
\[
m\le R=\exp((\log\log(3N))^3)=N^{o(1)}.
\]
Consequently even perfect square-root cancellation in the `m`-sum changes the estimate only by `N^{o(1)}`.  It cannot repair a fixed positive deficit `B_2-1` on any compact subset of the Baker complement.  Completing the `m`-sum modulo the giant prime `p\asymp N^T` is worse: its native length is subpower while the completion modulus has fixed-power size.

There is also a sign-bookkeeping obstruction.  Route115's provisional zero-mode cancellation uses the signed `mu(m_1)mu(m_2)` reciprocal-zeta structure.  Cauchy or absolute values in the cofactor variables before separating the zero mode would destroy that mechanism.  One can legally reserve such manipulation for the off-zero part, but then the available `m`-length is still only `N^{o(1)}` and no audited theorem supplies the required giant-prime average with the resulting CRT twist.

Thus cofactor dualization yields **no new fixed-power exponent polygon**.  At most it could matter on an infinitesimal/logarithmic boundary, for which no certified theorem was found.

## 6. Weakest missing theorem interface

The literal missing object is a pre-Cauchy, full-special-family prime-reciprocal average, uniform in the legal smooth weights and Poisson numerator.  For `Q=N^T`, `X=N^S`, `R=N^{o(1)}`, define schematically
\[
\mathcal A_R(Q,X)
=\sum_{m\le R}\sum_{p:\,pm\asymp Q}
\max_{(a,pm)=1}
\left|\sum_{r\asymp X\atop r\ \mathrm{prime}}
V_{p,m}(r/X)e_{pm}(a\bar r)\right|,
\]
with normalized smooth variation `N^{o(1)}`.  For a fixed cell `(T,S)`, the weakest useful statement is simply
\[
\boxed{\mathcal A_R(N^T,N^S)\ll N^{1-\eta}}
\]
for some `eta=eta(T,S)>0` (or the corresponding signed/Poisson-frequency average, which is weaker still).

A clean **uniform sufficient theorem for the entire central block** would be
\[
\boxed{\mathcal A_R(Q,X)\ll QX^{8/9-\eta}}
\qquad
(Q^{289/297+o(1)}\le X\le Q),
\]
for some fixed `eta>0`, with the same statement stable under the Route106 `N^{o(1)}` cofactor weights.  At the worst diagonal corner `T=S=9/17`, the exponent is exactly `1` before the `eta` saving.

Equivalently, a Baker-shaped theorem gaining `Q^{-1/36-eta}` over **both** terms of Baker Theorem 2 would suffice uniformly:
\[
\boxed{
\mathcal A_R(Q,X)
\ll Q^{-1/36-\eta}
\left(Q^{11/10}X^{4/5}+QX^{11/12}\right)Q^{o(1)}.
}
\]
The `1/36` is forced by Baker's second term at `T=S=9/17`; the first term would need only `1/90` there.

No theorem located in the audited literature through 2026-08-30 provides this near-prime full-family gain before Cauchy.

**Conclusion:** G244 does not extend Route115's Baker polygon.  The honest frontier in the provisional central Route106 block remains
\[
\boxed{T+\frac{11}{12}S=1},
\]
with the region on or above it unresolved by the audited theorem attachments.  This is a theorem-interface obstruction, not a proof of impossibility.  Goldbach remains OPEN.
