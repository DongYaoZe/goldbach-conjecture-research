# G368 RESULT — fixed-factor trilinear and character separation do not monetize the balanced all-small split; a quarter-power joint-factor gain would cross H5

Date: 2026-08-30
Durable child: `goldbach-g368-260830`

## Verdict

**Negative certificate for the strongest direct existing multilinear attachments, plus a quantitative missing-theorem target.**

Starting from G356's primitive all-small factorization

\[
u=de,\qquad M^{1/3}\lesssim D,E\lesssim M^{2/3},\qquad D\le E,
\]

G368 tested the two natural ways to exploit `d,e` before recombination:

1. Thomas Wright's 2026 fixed-denominator-factor refinement of Bettin–Chandee;
2. multiplicative-character / determinant separation of the reciprocal kernel.

Neither yields the required `o(N/log N)` estimate.

For Wright Theorem 2.1, fixing the smaller factor `d` is the optimal legal orientation. After exact Poisson normalization and restoration of the full `d` family, the **first theorem term alone** has scale

\[
\boxed{A M D^{1/2}E^{-1/8}N^{o(1)}}
\]

and exponent

\[
\boxed{W_1=\alpha+\frac78\beta+\frac58\delta
\ge \alpha+\frac{13}{12}\beta.}
\]

At the existing complete Bettin–Chandee wall `(alpha,beta)=(1/2,10/19)`, this is `61/57>1`. Thus the published fixed-factor theorem is polynomially too weak before its remaining four terms are even considered.

More sharply, even if one grants the favorable non-published replacement of Wright's oscillation factor by its natural `R`-sensitive version, the first-term exponent still satisfies

\[
\boxed{W_1^\sharp\ge\alpha+\beta>1}
\]

throughout H5. Therefore merely improving the oscillation factor cannot solve the balanced all-small sector; the fixed factor itself must be averaged or otherwise gain cancellation.

A generic multiplicative-character separation gives a second independent barrier. On the favorable primitive-numerator layer it reaches only

\[
\boxed{A^{3/2}M^{1/2}H^{-1/2}=A N^{1/2}}
\]

with `H=AM/N`. At `A~N^{1/2}`, this is exactly `N^{1+o(1)}` and supplies no logarithmic margin.

The resulting useful theorem target is a genuinely joint four-linear reciprocal estimate. A bound at the scale

\[
\boxed{
|\mathcal T_{A,D,E,H}(N)|
\ll N^{o(1)} A M E^{-1/8}
}
\]

for the exact canonical selector, with fixed adversarial even `N`, would give a real whole-balanced-sector extension to

\[
\boxed{\beta<8/15}
\qquad(A\asymp N^{1/2}),
\]

strictly beyond the current complete wall `10/19`. On the extremal legal split `E~M^{2/3}`, the same interface would reach `beta<6/11`.

No such theorem was found in the audited literature. Goldbach remains **OPEN**.

---

## 1. Starting block and fixed-N audit

Write the fixed Goldbach target as `N` and

\[
A=N^\alpha,\qquad M=N^\beta,
\qquad H\asymp\frac{AM}{N}.
\]

G356 gives, in the primitive all-small layer, a canonical squarefree factorization

\[
u=de,\qquad DE\asymp M,\qquad D=N^\delta,\quad E=N^\epsilon,
\]

which may be oriented with `D<=E`. Then

\[
\frac\beta3\le\delta\le\frac\beta2,\qquad
\frac\beta2\le\epsilon\le\frac{2\beta}3,\qquad
\delta+\epsilon=\beta.
\tag{1.1}
\]

The exact theorem-facing shape is schematically

\[
\mathcal T_{A,D,E,H}(N)
=\frac1H
\sum_{j\asymp H}\sum_{a\asymp A}\mu(a)
\sum_{d\asymp D}\sum_{e\asymp E}
\kappa(d)\kappa(e)\Xi(d,e)W(a,d,e,j)
 e_a(Nj\bar d\bar e),
\tag{1.2}
\]

with the inherited coprimalities and the exact canonical selector `Xi`.

Every average below is over `j,a,d,e`. The target `N` is fixed throughout; no target or shift averaging is substituted.

Route135's zero mode remains closed and is not reopened here.

---

## 2. Bettin–Chandee recombination gives no new region

Exact reciprocity gives

\[
e_a(Nj\overline{de})
=e_{de}(-Nj\bar a)e\!\left(\frac{Nj}{ade}\right).
\tag{2.1}
\]

If `d,e` are recombined to `u=de`, the first factor in (2.1) is exactly the ordinary trilinear Kloosterman-fraction geometry already used in Route125/135. The second factor is a smooth reciprocal correction on a dyadic box.

Therefore applying Bettin–Chandee only after recombination discards the new balanced anatomy and returns the hostile-certified Route135 polygon. At `alpha=1/2`, that complete-box theorem stops at

\[
\beta<10/19-\varepsilon.
\]

So any new H5 gain has to keep at least one of `d,e` visible at theorem application.

---

## 3. Primary-source ledger

### 3.1 Bettin–Chandee

S. Bettin and V. Chandee, *Trilinear forms with Kloosterman fractions*, Adv. Math. 328 (2018), 1234–1262; Theorem 1, arXiv:1502.00769 manuscript p.2.

For arbitrary dyadic coefficient sequences and `vartheta != 0`, Theorem 1 bounds

\[
\sum_{a,m,n\atop(m,n)=1}\nu_a\alpha_m\beta_n
 e\!\left(\vartheta\frac{a\bar m}{n}\right)
\]

by

\[
\|\alpha\|_2\|\beta\|_2\|\nu\|_2
\left(1+\frac{|\vartheta|A}{MN}\right)^{1/2}
\left((AMN)^{7/20+\varepsilon}(M+N)^{1/4}
 +(AMN)^{3/8+\varepsilon}(AN+AM)^{1/8}\right).
\tag{3.1}
\]

The averaging variables are the three theorem variables `a,m,n`; no Goldbach-target average is required. This source is used only to identify the recombined Route135 interface.

Cached source SHA-256:

`2755e3fdbf4f5e12e5ec1763fb3fcfff2bfc5d5874657e8a105fce8bc49cbb22`.

### 3.2 Wright 2026

Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177v2, revised 7 Aug 2026; Theorem 2.1, manuscript p.4.

For

\[
\mathcal B(M_w,N_w,A_w;R)
=\sum_{a_w,m,n\atop(m,nR)=1}
\nu_{a_w}\alpha_m\beta_n
 e\!\left(\vartheta\frac{a_w\bar m}{nR}\right),
\]

under `M_w<<N_w^2` and `R<<M_w^C` for a fixed large `C`, Theorem 2.1 states

\[
\begin{aligned}
\mathcal B\ll &M_w^\varepsilon\|\alpha\|_2\|\nu\|_2\|\beta\|_2
(A_wM_wN_w)^{1/2}R^{1/4}
\left(1+\frac{|\vartheta|A_w}{M_wN_w}\right)^{1/4}\\
&\times\left(
N_w^{-1/8}
+R^{1/8}N_w^{1/8}M_w^{-1/4}
+M_w^{1/10}R^{-3/20}A_w^{-1/20}N_w^{-3/20}
+N_w^{3/20}A_w^{-3/20}M_w^{-1/5}
+N_w^{3/8}M_w^{-1/2}
ight).
\end{aligned}
\tag{3.2}
\]

Cached v2 source SHA-256:

`c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`.

The current arXiv record was independently checked to be v2 on 2026-08-30. DRZ arXiv:2601.00292 v1 was not used.

---

## 4. Wright map and quantitative ledger

Use reciprocity (2.1), and for the purpose of testing the strongest black-box Wright attachment grant zero-cost separation of the smooth correction. Fix the **smaller** balanced factor `d` and map

\[
A_w=H,\qquad M_w=A,\qquad N_w=E,
\qquad R=D,\qquad\vartheta=-N.
\tag{4.1}
\]

For fixed `d`, the coupled canonical selector is simply part of the arbitrary `e` coefficient. The theorem's length condition is legal by fixed margin because

\[
E^2\ge M>N^\alpha=A
\]

in H5. Its fixed-factor polynomial condition is harmless.

The oscillation factor becomes

\[
\frac{N H}{AE}=D.
\tag{4.2}
\]

The coefficient norms are

\[
\|\mu(a)\|_2\ll A^{1/2},\quad
\|\kappa(e)\Xi(d,e)\|_2\ll E^{1/2}N^{o(1)},\quad
\|\nu_j\|_2\ll H^{1/2}N^{o(1)}.
\]

Thus the first term `E^{-1/8}` in (3.2), before restoring `d`, is

\[
H A E D^{1/2}E^{-1/8}N^{o(1)}.
\]

Restoring the Poisson `1/H` and

\[
\sum_{d\sim D}|\kappa(d)|\ll D N^{o(1)}
\]

gives

\[
\boxed{A M D^{1/2}E^{-1/8}N^{o(1)}}.
\tag{4.3}
\]

Hence

\[
W_1=\alpha+\frac78\beta+\frac58\delta
\ge\boxed{\alpha+\frac{13}{12}\beta}.
\tag{4.4}
\]

At `(alpha,beta)=(1/2,10/19)`, (4.4) is `61/57`. Therefore no logarithmic optimization can rescue this black-box application.

The opposite orientation is no better. Swapping `D,E` increases the first-term exponent by

\[
\frac58(\epsilon-\delta)\ge0,
\]

and may also violate `M_w<<N_w^2` when the new theorem variable `N_w=D` is near `M^(1/3)`.

---

## 5. Favorable stress test: restoring an R in the oscillation factor is still insufficient

Suppose, purely as a favorable hypothetical, that Wright's factor

\[
\left(1+\frac{|\vartheta|A_w}{M_wN_w}\right)^{1/4}
\]

could be sharpened to

\[
\left(1+\frac{|\vartheta|A_w}{R M_wN_w}\right)^{1/4}.
\]

This is **not** attributed to the published theorem. In the G368 map the latter is `O(1)` because `NH/(DAE)=1`.

The first-term scale would then be

\[
A M D^{1/4}E^{-1/8}N^{o(1)},
\]

with

\[
W_1^\sharp
=\alpha+\frac78\beta+\frac38\delta
\ge\boxed{\alpha+\beta}.
\tag{5.1}
\]

H5 has `alpha+beta>1`, so this favorable repair alone still cannot cross the wall. At the BC wall, the remaining missing `d`-saving ranges from more than `D^{-57/380}` at `D=M^(1/3)` to more than `D^{-9/40}` at `D=M^(1/2)`. Thus a `D^{-1/4}`-scale joint-factor gain is quantitatively sufficient and genuinely nontrivial.

---

## 6. Character/determinant route: an exact generic barrier

On the favorable primitive-numerator sublayer `(Nj,a)=1`, Fourier inversion on the unit group modulo squarefree `a` separates

\[
e_a(Nj\overline{de})
\]

into Dirichlet characters, with a Gauss coefficient. Even granting the square-root Gauss bound, the generic method cannot cross the target scale.

In the first live H5 collar relevant to G356 (in particular `10/19<=beta<=13/24` at `alpha=1/2`), one has `D<a` and `HE<a` by fixed power margin. There exact character orthogonality gives second moments of sizes

\[
aD N^{o(1)},\qquad aHE N^{o(1)}
\]

for the `d` polynomial and the grouped `j e` polynomial. Cauchy at this theorem-facing character stage, square-root Gauss size, and restoration of `a~A` yield after the Poisson normalization

\[
\boxed{A^{3/2}M^{1/2}H^{-1/2}N^{o(1)}}.
\]

Since `H=AM/N`, this is

\[
\boxed{A N^{1/2+o(1)}}.
\tag{6.1}
\]

At `A~N^(1/2)`, (6.1) lands exactly at `N^{1+o(1)}`. Thus generic character orthogonality / determinant large-sieve energy buys no theorem-scale margin. A successful spectral version has to exploit the arithmetic signs or correlations across the varying modulus family rather than only separate the reciprocal kernel.

No external large-sieve theorem is imported in this calculation; only finite character orthogonality is used.

---

## 7. Reusable missing theorem

### G368 multilinear H5 interface

Let `N` be fixed even, let

\[
H=AM/N,\qquad DE=M,\qquad D\le E,
\qquad M^{1/3+o(1)}\le D,E\le M^{2/3+o(1)},
\]

and let `Xi(d,e)` be the exact G356 canonical all-small selector. A sufficient new theorem is

\[
\boxed{
\frac1H\left|
\sum_{j\asymp H}\sum_{a\asymp A}\mu(a)
\sum_{d\asymp D}\sum_{e\asymp E}
\kappa(d)\kappa(e)\Xi(d,e)W(a,d,e,j)
 e_a(Nj\bar d\bar e)
\right|
\ll N^{o(1)} A M E^{-1/8}.
}
\tag{7.1}
\]

The theorem must be uniform in the inherited smooth weights and coprimalities and must retain fixed `N`. It is a genuinely four-linear reciprocal estimate: it cannot be obtained by freezing `d`, paying Wright's `D^(1/4)` loss, and then restoring `d` positively.

For the entire oriented balanced sector `E>=M^(1/2)`, (7.1) gives exponent at most

\[
\alpha+\frac{15}{16}\beta.
\]

At `alpha=1/2` this crosses `1` exactly at

\[
\boxed{\beta=8/15}.
\]

Thus any fixed-margin theorem of form (7.1) would extend the complete all-small H5 region from `10/19` to `8/15`. On cells with `E~M^(2/3)`, it would instead reach `beta<6/11`.

This is a theorem target, not a claimed estimate.

---

## 8. Reusable no-go statement

**Lemma G368.A — fixed-factor black-box barrier.**
Within the primitive G356 all-small balanced block, orient `D<=E`. An application of Wright Theorem 2.1 obtained by fixing `d`, mapping `(A_w,M_w,N_w,R)=(H,A,E,D)`, and then restoring the complete `d` family has first-term scale (4.3). Consequently its exponent is at least `alpha+13 beta/12`. In particular it cannot prove any H5 improvement at `alpha=1/2, beta>=10/19`.

Even if the theorem's oscillation factor is favorably replaced by the natural `R`-sensitive one, the first-term exponent is at least `alpha+beta`, so no part of the H5 exterior is reached without additional cancellation in the `d` family.

This is a no-go for this theorem attachment, not a lower bound for the arithmetic sum itself.

---

## 9. Goldbach

- Route135 zero mode: remains **closed**.
- Existing Bettin–Chandee/Wright trilinear machinery closes the G356 all-small sector: **NO**.
- Generic character/determinant separation closes it: **NO**.
- Missing four-linear theorem (7.1): **OPEN**.
- A theorem at (7.1) would give a real H5 gain to `beta<8/15` at `A~sqrt(N)`: **conditional theorem-interface calculation only**.
- Goldbach conjecture: **OPEN**.
