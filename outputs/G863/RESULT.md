# G863 RESULT — a prime minor-arc theorem for structured moving Stage-B masks via kernel variation

Date: 2026-09-01  
Durable child: `goldbach-g863-260901`  
Logical session: `s_75b9589b9251375be2a8bbd7`

## Executive verdict

\[
\boxed{\textbf{POSITIVE NEW MINOR-ARC INTERFACE; PHYSICAL STAGE B NOT YET CLOSED.}}
\]

There is a source-legal way to extend the classical Vaughan/Helfgott prime minor-arc input to a genuinely **moving, discrete, target-conditioned Stage-B coefficient without first tensorizing that coefficient in the hard prime**.

The correct hypothesis is not low projective rank. It is bounded **prime-indexed total variation of the complete short-side kernel**.

Let the hard primes in the dyadic interval be
\[
P<n_1<n_2<\cdots<n_J\le 2P,
\]
and let `K_n(alpha)` denote the complete theorem-facing Stage-B short-side kernel attached to hard prime `n`, after the already-certified reciprocal-phase reassembly but with the remaining exact support/one-count/target masks retained. Define
\[
\boxed{
\mathcal V_1(K;\mathfrak m)
:=\|K_{n_J}\|_{L^1(\mathfrak m)}
+\sum_{j<J}\|K_{n_{j+1}}-K_{n_j}\|_{L^1(\mathfrak m)}.
}
\tag{0.1}
\]
Then for every fixed desired logarithmic saving `A`, after choosing the ordinary global major-arc cutoff to be a sufficiently large fixed power of `log P`, one has
\[
\boxed{
\left|
\int_{\mathfrak m}
\sum_{P<n\le2P\atop n\ \mathrm{prime}}
(\log n)e(-cn\alpha)K_n(\alpha)\,d\alpha
\right|
\ll_A
P(\log P)^{-A-C-10}\,\mathcal V_1(K;\mathfrak m).
}
\tag{0.2}
\]
Consequently the Stage-B minor arcs satisfy the desired aggregate estimate
\[
\boxed{\mathcal E_{\rm minor}\ll P^2(\log P)^{-A}}
\tag{0.3}
\]
whenever, for some fixed `C`,
\[
\boxed{\mathcal V_1(K;\mathfrak m)\ll P(\log P)^C.}
\tag{0.4}
\]

This theorem is elementary once Vaughan's primary prime exponential-sum estimate is inserted: it is discrete Abel summation **pointwise in `alpha`**, followed by integration. The coefficient `K_n(alpha)` may be high-dimensional, discontinuous in `n`, depend on the fixed target `N`, and contain exact support masks. No scalar/projective decomposition in `n` is assumed.

For the physical G724 geometry there is a more checkable sufficient condition. Write
\[
K_n(\alpha)=F_n(\alpha)G_n(-\alpha),
\tag{0.5}
\]
where the two short-side sums run over `(A,p)` and `(B,p)` respectively. Exact product injectivity gives Parseval identities. If
\[
\sup_n\|F_n\|_2+\sup_n\|G_n\|_2\ll P^{1/2}L^C,
\tag{0.6}
\]
and the prime-indexed Hilbert path lengths obey
\[
\sum_{j<J}\|F_{n_{j+1}}-F_{n_j}\|_2
+\sum_{j<J}\|G_{n_{j+1}}-G_{n_j}\|_2
\ll P^{1/2}L^C,
\tag{0.7}
\]
then (0.4) follows immediately. In coefficient space (0.7) is an explicit weighted `ell^2` variation condition on the **actual moving masks**; no rank statement is involved.

Thus G863 materially weakens the G724/G752/G813 successor target:

> It is sufficient to show that the exact physical hard-prime-dependent Stage-B short-side packet traces a path of total weighted Hilbert variation `P^(1/2) log^{O(1)} P`, or more weakly that its complete Gram kernel has `L^1_alpha` path variation `P log^{O(1)} P`.

This condition accepts genuinely discrete masks. For example, a target exception or a support state that changes only at finitely/polylogarithmically many hard-prime cut points is harmless; more generally many local support changes are allowed if their total weighted `ell^2` boundary mass satisfies (0.7).

The condition also automatically excludes G752's adversarial phase coding. A bounded sequence can encode `e(cn alpha_0)` and destroy every minor-arc saving, but such a family cannot simultaneously have the required small BV path length on a minor frequency where Vaughan supplies arbitrary logarithmic cancellation.

**What is not proved:** the frozen maintained ancestry still packages the exact remaining family as
\[
\alpha_n(h,r,p)=c_h\mu(r)w_n(h,r,p)
\]
with `w_n` deliberately retaining one-count/support/localizer/gcd/fixed-target data. No frozen result available to G863 quantifies the prime-indexed variation of that entire discrete family. Immediate Wave35 predecessors G861/G862 had no output at both G863 dependency gates. Therefore G863 does **not** claim (0.4) or (0.7) for the exact physical `w_n`.

So the new status is:

\[
\boxed{
\textbf{the minor-arc source-class problem is reduced from projective rank to an explicit BV/Hilbert-variation test.}
}
\]

Physical prime-residual Stage B remains **OPEN** pending that test (and G814's separate major/main compatibility requirements). Goldbach remains **OPEN**.

---

## 1. Frozen starting point

The maintained Stage-B geometry is
\[
Ap_1-Bp_2=cn,
\qquad p_1,p_2\asymp G,
\qquad n\asymp P\ \text{prime},
\qquad A,B\asymp D=P/G,
\tag{1.1}
\]
with bounded nonzero `c`, fixed adversarial even `N`, and
\[
P^{1/3}<D<P^{3/7},\qquad DG=P.
\tag{1.2}
\]
Frozen G724 proves two facts that G863 uses positively:

1. `Ap` is injective in the physical aspect, so the complete slope-prime Fourier sum has an exact diagonal `L^2` norm;
2. retaining both slope families makes the aggregate short-side `L^2` cost `P` rather than paying an extra polynomial slope count.

Frozen G752/G813 then impose the essential source guardrail: the long-prime minor theorem cannot be applied to an arbitrary bounded scalar coordinate. The exact maintained coefficient is allowed to move with `n`, and pointwise rank one or even bounded projective dimension is insufficient.

Frozen G814 adds a different guardrail: changing an off-shell extension may alter major/minor pieces and the singular-integral main. G863 does not use arbitrary shell replacement and makes no major-arc claim. It controls the minor integral of whichever complete theorem-facing kernel has already been chosen legally.

---

## 2. Primary scalar prime input

### 2.1 Vaughan's theorem

The positive external input is R. C. Vaughan, *The Hardy-Littlewood Method*, 2nd ed., Cambridge Tracts in Mathematics 125, Cambridge University Press, 1997, Chapter 3, Theorem 3.1.

For
\[
f_x(\gamma)=\sum_{p\le x}(\log p)e(\gamma p),
\]
if `(a,q)=1`, `q<x`, and
\[
|\gamma-a/q|\le q^{-2},
\]
Vaughan gives the classical bound of the form
\[
\boxed{
f_x(\gamma)
\ll (\log x)^4
\left(xq^{-1/2}+x^{4/5}+x^{1/2}q^{1/2}\right).
}
\tag{2.1}
\]

G863 read the theorem in the authored primary book text. Cambridge's current book record identifies this as the second edition (print 1997; current digital record), not a withdrawn or superseded preprint. No correction/withdrawal issue was found.

For comparison/status only, G863 also rechecked H. A. Helfgott, *Minor arcs for Goldbach's problem*, arXiv:1205.5252. The current arXiv record on 2026-09-01 is v4, last revised 2013-12-30. Its Main Theorem treats the smoothed von-Mangoldt sum and supplies stronger explicit minor/tail estimates in its stated smooth class. G863 does not need to extend Helfgott beyond that printed class: Vaughan (2.1) plus Abel summation is enough for the new moving-mask theorem.

### 2.2 Uniform dyadic-prefix corollary

Fix a nonzero bounded integer `c`. For any fixed `B>0`, put
\[
Y=L^{2(B+8)},\qquad L=\log P.
\tag{2.2}
\]
Define the enlarged `c`-major set by
\[
\mathfrak M_c(B)
=
\bigcup_{q\le Y}\bigcup_{(a,q)=1}
\left\{
\alpha:\left|c\alpha-\frac aq\right|\le\frac{Y}{P}
\right\},
\tag{2.3}
\]
and let `mathfrak m_c(B)` be its complement.

For every `alpha in mathfrak m_c(B)`, Dirichlet approximation with
\[
Q=P/Y
\]
gives
\[
\left|c\alpha-a/q\right|\le\frac1{qQ},\qquad q\le Q.
\]
If `q<=Y`, then `alpha` would lie in (2.3). Hence
\[
Y<q\le P/Y.
\tag{2.4}
\]
Since `q<=Q`, the approximation error is at most `q^{-2}`. Applying (2.1) uniformly for every `x in [P,2P]`,
\[
\begin{aligned}
|f_x(c\alpha)|
&\ll L^4\left(PY^{-1/2}+P^{4/5}+PY^{-1/2}\right)\\
&\ll_B PL^{-B-2}
\end{aligned}
\tag{2.5}
\]
for sufficiently large `P`.

Subtracting the prefix at `P` yields
\[
\boxed{
\sup_{\alpha\in\mathfrak m_c(B)}
\sup_{P\le t\le2P}
\left|
\sum_{P<p\le t}(\log p)e(cp\alpha)
\right|
\ll_B PL^{-B-2}.
}
\tag{2.6}
\]

Because `c=O(1)`, every rational center for `c alpha` of denominator `<=Y` gives a rational center for `alpha` of denominator `O_c(Y)`. Thus (2.3) is contained in the ordinary global polylogarithmic major arcs after a fixed enlargement. It creates no new major geometry relative to G724.

**Classification:** literature theorem + elementary Dirichlet deduction.

---

## 3. Moving-kernel Abel theorem

### Theorem G863.A — prime-indexed BV minor-arc theorem

Let `n_1<...<n_J` be the primes in `(P,2P]`. Let `K_{n_j}(alpha)` be arbitrary measurable complex functions on `mathfrak m_c(B)`. No factorization, smoothness in `n`, or dimension bound is assumed. Then
\[
\boxed{
\left|
\int_{\mathfrak m_c(B)}
\sum_{j=1}^J
(\log n_j)e(cn_j\alpha)K_{n_j}(\alpha)
\,d\alpha
\right|
\ll_B
PL^{-B-2}\,\mathcal V_1(K;\mathfrak m_c(B)),
}
\tag{3.1}
\]
with `mathcal V_1` as in (0.1).

### Proof

For fixed `alpha`, define prime-prefix sums
\[
A_j(\alpha)=\sum_{i\le j}(\log n_i)e(cn_i\alpha).
\]
By (2.6),
\[
\sup_j|A_j(\alpha)|\ll_B PL^{-B-2}
\tag{3.2}
\]
uniformly on the minor arcs.

Discrete summation by parts gives the exact identity
\[
\sum_{j=1}^J
(\log n_j)e(cn_j\alpha)K_{n_j}(\alpha)
=
A_JK_{n_J}
+
\sum_{j<J}A_j\bigl(K_{n_j}-K_{n_{j+1}}\bigr).
\tag{3.3}
\]
Take absolute values, integrate over `mathfrak m_c(B)`, and use (3.2). This gives (3.1).

No step takes an absolute value inside the physical coefficient before the Abel identity. No Möbius, kappa, or root-number sign is credited as cancellation; all such data may remain inside `K_n`.

**Classification:** `proved_lemma/theorem` from the stated primary scalar input.

### Corollary G863.B — arbitrary fixed logarithmic saving

If for some fixed `C`
\[
\mathcal V_1(K;\mathfrak m_c(B))\ll PL^C,
\tag{3.4}
\]
then choosing `B=A+C+4` in the major/minor decomposition yields
\[
\boxed{
\mathcal E_{\rm minor}\ll P^2L^{-A}.
}
\tag{3.5}
\]
Thus any prescribed fixed logarithmic strength is available.

The important point is that `C` is fixed. No `N^{o(1)}` or unknown projective entropy may be hidden inside it.

---

## 4. Direct physical Hilbert-variation criterion

Theorem G863.A is stated on the complete kernel and is the weakest clean variation hypothesis found in this audit. For the G724 packet it has a concrete coefficient-space sufficient condition.

Write
\[
F_n(\alpha)
=
\sum_{A\asymp D}\sum_{p\asymp G}
 u_n(A,p)\Lambda(p)e(Ap\alpha),
\tag{4.1}
\]
\[
G_n(\alpha)
=
\sum_{B\asymp D}\sum_{p\asymp G}
 v_n(B,p)\Lambda(p)e(Bp\alpha),
\tag{4.2}
\]
and
\[
K_n(\alpha)=F_n(\alpha)G_n(-\alpha).
\tag{4.3}
\]
The arrays `u_n,v_n` may contain exact support masks and may change with `n`.

By G724 product injectivity,
\[
\|F_n\|_2^2
=
\sum_{A,p}|u_n(A,p)|^2\Lambda(p)^2,
\tag{4.4}
\]
and, for any two hard primes `n,n'`,
\[
\boxed{
\|F_{n'}-F_n\|_2^2
=
\sum_{A,p}|u_{n'}(A,p)-u_n(A,p)|^2\Lambda(p)^2.
}
\tag{4.5}
\]
The same identities hold for `G`.

Now
\[
K_{n'}-K_n
=(F_{n'}-F_n)G_{n'}+F_n(G_{n'}-G_n),
\]
so by Cauchy,
\[
\|K_{n'}-K_n\|_1
\le
\|F_{n'}-F_n\|_2\|G_{n'}\|_2
+
\|F_n\|_2\|G_{n'}-G_n\|_2.
\tag{4.6}
\]
Therefore, if
\[
M_F:=\sup_n\|F_n\|_2,
\qquad
V_F:=\sum_{j<J}\|F_{n_{j+1}}-F_{n_j}\|_2,
\tag{4.7}
\]
and likewise `M_G,V_G`, then
\[
\boxed{
\mathcal V_1(K)
\ll M_FM_G+V_FM_G+M_FV_G.
}
\tag{4.8}
\]

Hence the explicit condition
\[
M_F,M_G,V_F,V_G\ll P^{1/2}L^C
\tag{4.9}
\]
is sufficient for arbitrary logarithmic minor-arc saving.

### Gram specialization

When the two short sides are the same Gram family, `G_n` is the appropriate conjugate/reindexed copy of `F_n`, and
\[
\||F_{n'}|^2-|F_n|^2\|_1
\le
(\|F_{n'}\|_2+\|F_n\|_2)
\|F_{n'}-F_n\|_2.
\tag{4.10}
\]
Thus it is enough that
\[
\boxed{
\sup_n\|F_n\|_2\ll P^{1/2}L^C,
\qquad
\sum_{j<J}\|F_{n_{j+1}}-F_{n_j}\|_2
\ll P^{1/2}L^C.
}
\tag{4.11}
\]

This is a high-dimensional theorem. The span of the vectors `u_n` may have polynomial dimension; only their total path length matters.

**Classification:** proved exact Hilbert-space corollary.

---

## 5. What this says for literal support masks

Suppose schematically
\[
u_n(x)=a_n(x)1_{S_n}(x),
\qquad x=(A,p),
\]
with `|a_n|<=L^C`. Let
\[
\Delta_j=S_{n_{j+1}}\triangle S_{n_j}
\]
be the support boundary crossed between consecutive hard primes. Ignoring the separately controlled smooth-amplitude drift, (4.5) gives
\[
\|F_{n_{j+1}}-F_{n_j}\|_2
\ll
L^C
\left(
\sum_{x\in\Delta_j}\Lambda(p_x)^2
\right)^{1/2}.
\tag{5.1}
\]
Therefore a sufficient exact mask condition is
\[
\boxed{
\sum_j
\left(
\sum_{x\in\Delta_j}\Lambda(p_x)^2
\right)^{1/2}
\ll P^{1/2}L^C.
}
\tag{5.2}
\]

This is much more permissive than saying the support is fixed:

- one or finitely many target-forced jumps are harmless;
- polylogarithmically many global support changes are harmless;
- many local changes are allowed if their weighted square-root boundary masses have small total;
- a smooth localizer whose normalized derivative in `n/P` is `L^{O(1)}` contributes only fixed-polylog Hilbert variation after the ordinary derivative/Abel ledger.

Conversely, a mask which substantially rewrites a positive fraction of the slope-prime packet at a power-size number of hard primes will normally violate (5.2). Thus the theorem gives a concrete hostile test, not a vague regularity assumption.

---

## 6. Relation to G724 projective rank

G724 asks for a decomposition
\[
K_n(\alpha)=\sum_\rho t_\rho(n)H_\rho(\alpha)
\]
with a small projective norm and each `t_rho` lying in a source-legal prime Fourier class.

G863 yields a new source-legal scalar class:
\[
\boxed{\text{prime-indexed bounded variation}.}
\]
Indeed applying Theorem G863.A termwise gives the projective-BV criterion
\[
\boxed{
\sum_\rho
\|t_\rho\|_{BV(\mathcal P_P)}
\|H_\rho\|_{L^1(\mathfrak m)}
\ll PL^C
\Longrightarrow
\mathcal E_{\rm minor}\ll P^2L^{-A}.
}
\tag{6.1}
\]
If `H_rho=F_{u_rho}F_{v_rho}`, then
\[
\|H_\rho\|_1\le
\|F_{u_\rho}\|_2\|F_{v_\rho}\|_2.
\tag{6.2}
\]
So G724's unspecified source seminorm `mathcal T(t_rho)` may, on the minor arcs, be replaced by the explicit discrete BV norm.

More importantly, Theorem G863.A does not require such a decomposition at all. Direct kernel BV can hold even if the vector family has large span/projective rank.

Thus projective complexity and hard-prime variation are different currencies:

- low rank + source-legal coordinates is sufficient by G724/G752;
- high rank + short BV path is sufficient by G863;
- low rank with a phase-coded high-variation coordinate can still fail, exactly as G752 warns.

---

## 7. Why the G752 phase counterexample is not admitted

Let `alpha_0` be a fixed frequency with denominator of fixed-power size, so it lies outside every fixed-polylog major system for sufficiently large `P`. Put
\[
t_n=e(-cn\alpha_0).
\tag{7.1}
\]
Then at `alpha=alpha_0`,
\[
\sum_{P<n\le2P\atop n\ \mathrm{prime}}
(\log n)t_ne(cn\alpha_0)
=
\sum_{P<n\le2P\atop n\ \mathrm{prime}}\log n
\asymp P.
\tag{7.2}
\]
So no coefficient-blind minor theorem can hold.

Theorem G863.A is consistent with this obstruction. If (7.1) had bounded variation `L^{O(1)}` uniformly at arbitrarily strong polylog major cutoffs, Abel plus (2.6) would force (7.2) to be `P L^{-A}` for arbitrary fixed `A`, contradiction. Hence the phase-aligned family necessarily has correspondingly large prime-indexed variation in the relevant regime.

Thus the BV hypothesis is not cosmetic: it removes exactly the adversarial frequency-encoding freedom identified by G752.

---

## 8. Audit against the exact maintained `w_n`

The frozen ancestry available to G863 says
\[
\alpha_n(h,r,p)=c_h\mu(r)w_n(h,r,p),
\tag{8.1}
\]
where `w_n` is deliberately not factorized and retains:

- prescribed residual-window one-count selectors;
- smooth/localizer weights;
- gcd and numerator restrictions;
- fixed adversarial target dependence;
- physical/root-number/reciprocity data remaining at the relevant stage.

Later frozen results remove several apparent hard-`n` difficulties:

1. the reciprocal modular pair collapses exactly on the live affine incidence;
2. the surviving reciprocal phase is independent of `n`;
3. the hard-prime Vaughan packet can be reassembled to the genuine prime/von-Mangoldt family plus already-small pieces;
4. many unit/gcd conditions are automatic on the strict scale, with target-divisor hard primes sparse;
5. the `(A,B)=1` cross-slope projector has a separate logarithmic projective treatment.

These facts make a small BV norm plausible for some pieces, but they do **not** prove (0.4), (4.11), or (5.2) for the complete remaining discrete support family. G813's exact complaint therefore survives in a sharpened form:

\[
\boxed{
\text{compute the prime-indexed weighted }\ell^2\text{ path length of the exact remaining masks.}
}
\tag{8.2}
\]

At both dependency checks performed by G863, `outputs/G861` and `outputs/G862` were absent. They were not used even provisionally. G824/G830 were also not used positively.

### Parent-facing binary test

A future extraction of the literal arrays `u_n` can now settle the minor-arc attachment by one of two concrete outcomes:

- **PASS:** prove (4.11), or directly (0.4). Then the complete moving-mask minor arcs close with arbitrary fixed logarithmic room, without proving low projective rank.
- **FAIL:** exhibit a subfamily forcing `V_F>P^{1/2+epsilon}` or `mathcal V_1(K)>P^{1+epsilon}` for some fixed `epsilon>0`. Then the direct Abel/BV route is power-supercritical and a genuinely oscillatory/vector-valued theorem is still required.

This is substantially more falsifiable than the former statement “show the mask is structured.”

---

## 9. Major arcs and G814 guardrail

G863 is a **minor-arc theorem**. It does not claim that BV regularity alone proves the corresponding major-arc asymptotic.

G814 remains binding: the same theorem-facing extension must have the correct physical real-shell/main functional. An arbitrary off-shell replacement can preserve the exact incidence count while changing major and minor pieces separately.

The present theorem avoids that problem by taking `K_n(alpha)` as the already-chosen complete theorem-facing kernel and proving only a bound for its minor integral. If a future G861-style extraction shows that the **original/legal physical extension itself** satisfies the BV criterion, no replacement is needed and G814's off-shell objection is automatically avoided on the minor side. Major-arc source legality and main compatibility must still be checked independently.

---

## 10. Weakest clean sufficient hypothesis found

There are three nested sufficient conditions:

### Level 1 — direct kernel variation (weakest in this audit)
\[
\boxed{
\|K_{n_J}\|_1+
\sum_j\|K_{n_{j+1}}-K_{n_j}\|_1
\ll PL^C.
}
\tag{10.1}
\]
No rank, dimension, smoothness, or scalar separation.

### Level 2 — Hilbert path variation
\[
\boxed{
M_F,M_G,V_F,V_G\ll P^{1/2}L^C.
}
\tag{10.2}
\]
This is easier to verify from exact Stage-B coefficient arrays because product injectivity converts the Fourier norms to coefficient `ell^2` norms.

### Level 3 — projective BV
\[
\boxed{
\sum_\rho
\|t_\rho\|_{BV}
\|F_{u_\rho}\|_2
\|F_{v_\rho}\|_2
\ll PL^C.
}
\tag{10.3}
\]
This is useful if a partial tensorization exists, but it is not required.

G863 does not call (10.1) logically necessary for every conceivable prime minor-arc theorem. It is the **weakest direct variation/projective hypothesis proved sufficient here from the classical scalar prime bound alone**.

---

## 11. Claim-status table

| Claim | G863 status |
|---|---|
| Vaughan scalar prime exponential-sum estimate (2.1) | **literature / primary source checked** |
| arbitrary fixed-log uniform dyadic-prefix minor bound (2.6) after polylog major enlargement | **proved from Vaughan + Dirichlet** |
| moving kernel may depend on `alpha` and fixed target `N` | **YES** |
| arbitrary discrete support masks accepted without tensorization | **YES, subject to direct BV norm (10.1)** |
| Theorem G863.A | **proved_lemma/theorem** |
| Hilbert-variation criterion (4.9)/(4.11) | **proved_lemma** |
| support-boundary criterion (5.2) | **proved sufficient condition** |
| projective BV criterion (6.1) | **proved sufficient condition** |
| low projective rank necessary | **NO** |
| arbitrary bounded moving masks controlled | **NO / impossible by phase coding** |
| exact physical `w_n` satisfies G863 BV criterion | **OPEN — not established by available frozen ancestry** |
| G861/G862 evidence used | **NO — outputs absent at dependency gates** |
| physical Stage-B minor arcs closed | **CONDITIONAL on BV test** |
| physical Stage B as a whole | **OPEN; major/main compatibility also remains** |
| binary Goldbach | **OPEN** |

---

## 12. Reusable theorem statement

### Theorem G863 — structured moving-mask prime minor arcs

Fix a nonzero bounded integer `c` and a dyadic hard-prime interval `(P,2P]`. For every fixed `A>0` there exists a fixed polylogarithmic global major-arc cutoff such that the following holds on its complement. Let `K_n(alpha)` be any measurable complex kernel indexed by hard primes `n in (P,2P]`, possibly depending on a fixed adversarial target and containing exact discrete support masks. If
\[
\|K_{n_J}\|_{L^1}
+
\sum_{j<J}\|K_{n_{j+1}}-K_{n_j}\|_{L^1}
\ll PL^C
\]
for a fixed `C`, then
\[
\int_{\mathfrak m}
\sum_{P<n\le2P\atop n\ \mathrm{prime}}
(\log n)e(-cn\alpha)K_n(\alpha)d\alpha
\ll_A P^2L^{-A}.
\]

If `K_n=F_nG_n` and the two short-side Fourier families have natural `P^(1/2)L^{O(1)}` size and total prime-indexed `L^2` variation `P^(1/2)L^{O(1)}`, the kernel hypothesis follows automatically.

This theorem supplies a source-legal direct route around the G813 scalar-coordinate obstruction. It does not prove that the exact physical Stage-B family meets the variation hypothesis.

## Final conclusion

**G863 produces a genuine positive theorem interface.** The hard-prime prime minor-arc input does not require the exact moving Stage-B mask to be smooth or low-rank. A complete discrete mask can be carried intact through the minor arcs if its **aggregate prime-indexed kernel variation** is only the natural short-side mass times a fixed polylogarithm. The classical Vaughan prime bound plus Abel summation then gives arbitrary fixed logarithmic saving.

The remaining physical question is now sharply quantitative: determine the weighted `ell^2`/kernel path variation of the exact residual one-count/support/target-conditioned `w_n` family. The current frozen ancestry does not determine that norm, so G863 does not close physical Stage B. **Goldbach remains OPEN.**
