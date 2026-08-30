# G206 TRACE

Date: 2026-08-30
Durable child: `goldbach-g206-260830`
Logical session: `s_c16a4e1f6bd44f33c891fcb7`
Workspace: `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`

## 0. Scope and protocol

Task G206 asks for the **complete prime–prime arithmetic cell**
\[
a=p\asymp N^t,\qquad c=q\asymp N^t,\qquad b,d\asymp N^{1-t},
\qquad pb+qd=N,
\]
in the post-Bettin–Chandee corridor
\[
\frac{17}{33}<t<\frac{9}{17}.
\]
The point is explicitly not to prove a fixed-`p` or fixed-`q` slice: all `p,q` family counts and all Poisson-frequency counts have to be restored before comparing to the target `o(N/log N)`.

I read `00_RESEARCH_PROTOCOL.md`, `tasks/G206.md`, Routes 093/094/097/098, and outputs G178/G183/G196 before using the literature. I did not use Lean/lake and did not push.

Route093 supplies the bookkeeping rule used below: an arithmetic subsector may have its **off-zero / centered discrepancy** bounded, but its local `h=0` Poisson term is not to be deleted independently. The zero terms are retained and recombined at complete-shell level before invoking the shell zero-mode deletion theorem.

## 1. Starting normalization

Route086 gives the exact coupled convolution
\[
T_N=\sum_{ab+cd=N}\mu(a)\mu(c)\log b\,G_N(d),
\qquad G_N(1)=\mathfrak S(N),\quad G_N(d)=\log d\ (d>1).
\]
On a smooth fixed-share interior box, write
\[
A=C=P=N^t,\qquad B=D=N^{1-t},\qquad PB\asymp QD\asymp N.
\]
For the prime–prime cell `a=p`, `c=q`, distinct primes have `(p,q)=1`. The diagonal `p=q` forces `p\mid N`; since `p\asymp N^t>N^{1/2}` in the corridor, at most one such prime occurs, so it is negligible and may be separated.

For `p\neq q`, solving in `d` gives
\[
d\equiv N\bar q\pmod p.
\]
If `F_{p,q}(d)` denotes the localized smooth `d`-weight (including the `b=(N-qd)/p` localization and logarithms), Poisson modulo `p` gives
\[
\sum_{d\equiv N\bar q\,(p)}F_{p,q}(d)
=\frac1p\sum_{h\in\mathbb Z}\widehat F_{p,q}(h/p)
 e_p(Nh\bar q).
\]
The `h=0` term is retained. Smooth Fourier decay restricts the nonzero frequencies to
\[
|h|\ll HN^\varepsilon,
\qquad H:=\frac{P}{D}=N^{2t-1},
\]
and
\[
\frac1p\widehat F_{p,q}(h/p)
=\frac{D}{P}\,W_{p,h}(q/P)
=H^{-1}W_{p,h}(q/P),
\]
up to polylogarithmic factors. On a fixed-share smooth box the normalized weights have uniformly bounded total variation (again up to `log(N)^O(1)`): differentiating the `b`-localizer with respect to `q` costs `d/(pB)\asymp 1/P`, and the Fourier-transformed smooth factors obey the same natural `P^{-1}` scale.

Thus the complete off-zero prime–prime cell is reduced to
\[
E_{pp}^{\ne0}
\ll \frac{D}{P}
\sum_{0<|h|\ll HN^\varepsilon}
\sum_{p\asymp P\atop p\ {
m prime}}
\left|\sum_{q\asymp P\atop q\ {
m prime}}
W_{p,h}(q/P)e_p(Nh\bar q)\right|
+O(N^{-100}),
\]
with polylogarithmic factors suppressed.

If `p\mid Nh`, Baker's theorem below requires `(Nh,p)=1`. Here `|h|\ll HN^\varepsilon<P` throughout the corridor, hence `p\nmid h` for large `N`; the only exceptional possibility is `p\mid N`. Because `p>N^{1/2}`, there is at most one such `p`, and its contribution is trivially negligible compared with `N/log N`.

## 2. Primary-source audit

### 2.1 Bettin–Chandee

Local primary source: `outputs/G55/bettin_chandee_primary.tex`, theorem `thm:boundTri`.

It bounds
\[
\sum_{h,m,n}\nu_h\alpha_m\beta_n e(\vartheta h\bar m/n)
\]
by the standard `7/20` and `3/8` trilinear terms. Route094's direct symmetric substitution gives exactly the already-known cutoff `t<17/33`; hence it has no post-boundary overlap for G206.

### 2.2 Maynard

Local primary source: `outputs/G127/sources/maynard_III/Uniform.tex`, Zhang Type-II proposition `prpstn:Zhang`.

The usable modulus has a product factorization `q=q_1q_2` and satisfies the oriented inequalities which, in the symmetric case, permit `t<9/17`. G196 independently solved the factor window. A prime modulus `p\asymp P` has no nontrivial factor in that required window, so the prime–prime cell lies in the factorability complement. This is a support mismatch, not a numerical loss.

### 2.3 Fouvry–Kowalski–Michel

Downloaded primary arXiv source under this task:

- `outputs/G206/sources/fkm_1211.6043.tar`
- decompressed TeX payload `outputs/G206/sources/fkm_1211.6043.tar.ungz`

Theorem `primesumthm` ("Trace weights vs. primes") gives, for a nonexceptional bounded-conductor trace weight modulo a prime `p`,
\[
\sum_{q\ \mathrm{prime}}K(q)V(q/X)
\ll Q_V X(1+p/X)^{1/6}p^{-\eta},
\qquad \eta<\frac1{24}.
\]
For `K(q)=e_p(A\bar q)` and `X\asymp p\asymp P`, the strongest pointwise modulus saving is therefore `P^{-1/24+o(1)}`. Restoring all outer prime moduli `p\asymp P` and the `h`-family (whose cardinality cancels the Poisson factor `D/P=H^{-1}`) gives at best
\[
E_{pp}^{\ne0}\ll P^{2-1/24+o(1)}.
\]
To beat `N`, one would need `t<24/47\approx0.510638`, which is strictly below `17/33\approx0.515151`. Hence FKM pointwise prime-trace cancellation has **no G206 overlap after the full `p`-family is restored**.

### 2.4 Korolev

Downloaded primary arXiv source under this task:

- `outputs/G206/sources/korolev_1610.09171.tar`
- decompressed TeX payload `outputs/G206/sources/korolev_1610.09171.tar.ungz`

Korolev's Theorem 5 concerns
\[
\sum_{n\le x}\mu(n)e_q(an^*+bn)
\]
for a prime modulus `q` and `x\ge q^{1/2+\varepsilon}`. The paper's general setup is for multiplicative coefficients; this does not directly supply the required prime-indicator inner sum together with a complete outer modulus average. Thus it is not the right G206 interface by itself.

### 2.5 Pascadi

Local primary text: `outputs/G38/pascadi_2505.00653.txt`, arXiv:2505.00653. Proposition 4.5 / Theorem 1.3(i) reaches level `x^{5/8-o(1)}` for primes with **triply-well-factorable modulus weights**. The prime-support modulus selector `1_{p\asymp P}` is not triply well factorable: choose a balanced three-factor decomposition of the level; a prime `p\asymp P` cannot be represented as a product of three nontrivial medium factors in those supports. The theorem also presents the residue `a` as fixed. Hence this does not directly estimate the G206 prime-modulus family.

### 2.6 Wright

Local primary source: `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`, "Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions".

The progression theorem in the abstract handles an unbalanced convolution with the short variable as small as
\[
N_{\rm short}\le Q^{-11/12}X^{17/36-\varepsilon}
\]
in its first advertised regime; the `BCimprovement` theorem instead exploits a **fixed factor `R`** in a denominator. In G206 the pre-Poisson convolution factors have lengths `P=N^t` and `D=N^{1-t}`, so the shorter factor is still `N^{1-t}` with exponent about `0.47--0.485`, far outside Wright's very-short-factor regime; and the fixed-`R` theorem does not average a full `R`-family. No direct closure follows.

## 3. Decisive primary input: Baker's complete modulus average

Primary PDF downloaded under this task:

`outputs/G206/sources/baker_2012_prime_kloosterman.pdf`

Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), 351–372.

Theorem 2 defines
\[
S_q(a;x)=\sum_{x<r\le2x\atop r\ {
m prime},\ (r,q)=1}e(a\bar r/q)
\]
and proves, for `Q^{1/2}\le x\le 2Q`,
\[
\boxed{
\sum_{q\asymp Q}\max_{(a,q)=1}|S_q(a;x)|
\ll
\left(Q^{11/10}x^{4/5}+Qx^{11/12}\right)Q^\varepsilon.
}
\tag{B}
\]
Crucially, the outer sum is already over the **complete modulus family**. Therefore restricting it to prime moduli only makes it smaller.

In the proof of Theorem 2, Baker introduces the interval form `S_q(a;x,\beta)` for `0<\beta\le1` and establishes the same displayed bound (equation (3.1)) for these interval sums. The proof is uniform in the interval endpoint parameter. Abel/Stieltjes summation therefore yields the corresponding bound for smooth dyadic prime weights whose normalized sup norm and total variation are `log(N)^O(1)`, exactly what is needed for the `W_{p,h}` above.

Apply (B) with
\[
Q=x=P,
\qquad a=Nh,
\]
for every nonzero admissible `h`. Then
\[
\sum_{p\asymp P\atop p\ {
m prime}}
\left|\sum_{q\asymp P\atop q\ {
m prime}}
W_{p,h}(q/P)e_p(Nh\bar q)\right|
\ll
\left(P^{19/10}+P^{23/12}\right)P^\varepsilon\log(N)^{O(1)}.
\]
The second term dominates. Restoring the whole frequency family and the Poisson prefactor gives
\[
\begin{aligned}
E_{pp}^{\ne0}
&\ll \frac{D}{P}\,(HN^\varepsilon)
P^{23/12+\varepsilon}\log(N)^{O(1)}\\
&=P^{23/12+o(1)}
=N^{(23/12)t+o(1)},
\end{aligned}
\]
because
\[
\frac{D}{P}H=1.
\]
This is the family-restored estimate; there is no hidden extra factor `#\{p\}` or `#\{q\}` left to pay.

Therefore
\[
E_{pp}^{\ne0}=o(N/\log N)
\]
for every fixed
\[
\boxed{
\frac{17}{33}<t<\frac{12}{23}.
}
\]
The interval is genuinely nonempty:
\[
\frac{12}{23}-\frac{17}{33}=\frac5{759}>0.
\]
Numerically it is approximately
\[
0.515151<t<0.521739.
\]

## 4. First theorem mismatch above the positive strip

Baker's first term `Q^{11/10}x^{4/5}` at `Q=x=P` is `P^{19/10}`, which by itself would permit `t<10/19\approx0.526316`. The **second term**
\[
Qx^{11/12}=P^{23/12}
\]
is larger and becomes exactly `N` at
\[
\boxed{t=12/23}.
\]
Thus the first quantitative theorem mismatch after the newly covered strip is precise: Baker Theorem 2's `Qx^{11/12}` term is too large for `t\ge12/23`. At the endpoint its `P^\varepsilon`/polylog losses preclude `o(N/log N)`.

A theorem improving this second term to `Qx^{11/12-\delta}` (or an equivalent family-average gain) would move the prime–prime frontier to the right. Pointwise FKM/Korolev bounds do not repair this, because the lost complete outer-modulus average is exactly what Baker supplies.

## 5. Zero/principal bookkeeping and exact claim

This result controls the **complete prime–prime off-zero Poisson discrepancy** in the interval
\[
17/33<t<12/23.
\]
It does **not** delete the prime–prime `h=0` term. That local principal term is retained, as required by Route093, and must be recombined with zero/principal contributions from the other arithmetic sectors of the complete smooth shell before any shell-level zero-mode deletion is invoked.

Accordingly, G206 proves a new nonempty post-BC range for centered/off-zero control of the complete prime–prime cell, but it does not by itself close the full Goldbach shell or the Goldbach conjecture.

## 6. Source acquisition notes

The arXiv e-print endpoints for FKM and Korolev returned gzip-wrapped single-TeX payloads rather than tar archives; Windows `tar` failed on one wrapper, so I identified the gzip signature and decompressed them directly. Baker's primary PDF was downloaded into the G206-owned source directory. No Goldbach-workspace files outside `outputs/G206` were written by this child.

Final validation:

- Baker PDF SHA-256: `2B1B0690E08489B077BB632FEF2D6EA777EBE6684DC02EFE5D6AF9E67127CBDA`.
- `RESULT.md` SHA-256: `9C2613D868394A190E82182ED2B70B80A490F7C554FC838235A34C4403E6EF17`.
- Exact arithmetic rechecked: `12/23-17/33=5/759`, `(23/12)(12/23)=1`, and `24/47<17/33<12/23<9/17`.
- Secret scan on `outputs/G206/**/*`: no findings.
- No Lean/lake invocation and no push.
