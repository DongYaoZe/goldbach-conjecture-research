# G279 TRACE — Coordinate change: multilinear/determinant reparameterization

Date: 2026-08-30
Durable child: `goldbach-g279-260830`
Local Shell logical session: `s_fbbb2b7332d08314ec238c19`
Session run: `r_e904179d845032b3e5d035ff`
Role: research

## Scope / independence discipline

- Read `tasks/G279.md` and `00_RESEARCH_PROTOCOL.md` first.
- Read the cited parent routes independently: 111, 116, 117, 118, 120, 121, 122.
- Read older project theorem-interface routes 024, 070, 088, 089, 094, 096 only as parent/bibliography/obstruction maps.
- Did **not** read sibling child `RESULT.md` or `TRACE.md` files.
- No Lean/lake. No push.
- Before G279 writes, `outputs/G279` did not exist. The only deliberate project-workspace writes made by this child are `outputs/G279/TRACE.md` and `outputs/G279/RESULT.md`.

## Starting hard slice

Route111 leaves, after the maximal Möbius-BV collar,

\[
T(N)=\sum_{2\le b\le N^{1/2}L^B}(\log b)
\sum_{Q_{\rm BV}<a<(N-R)/b}\mu(a)\mu(N-ab),
\qquad
Q_{\rm BV}=N^{1/2}L^{-B},
\]

with target `o(N/L)`. Thus any fixed-power dyadic theorem must work with
\(A=N^{\alpha}\), \(\alpha\ge 1/2+o(1)\), while retaining fixed even target \(N\).

Route121 identifies the same object as the `q=1` selector-retained hard face.

## First coordinate tests and corrections

1. A direct determinant rewrite of `ab+y=N` is sign-degenerate relative to the standard positive determinant equation. The determinant corollary is also quantitatively too crude in the post-BV square-root range. This was not used for the final lemma.
2. A naive rewrite `ab\equiv N (mod y)` followed by Poisson in `b` is **not exact**: it also counts `ab+k y=N` with arbitrary integer quotient `k`. This was explicitly rejected.
3. The symmetric Route088 four-variable Poisson lemma cannot simply be transplanted: there the second smooth variable enforces the additive equality while Poisson is taken in another smooth variable. Route111 is the `d=1`-type degeneration with only one smooth logarithmic variable.

These checks isolate the exact fix: keep the congruence, but insert a smooth selector for the integer quotient equal to 1 before Poisson.

## Exact quotient-isolating Poisson transform

Take a smooth dyadic block

\[
S_{A,B,Y}(N)=
\sum_{ab+y=N}\mu(a)\mu(y)(\log b)
W_A(a)W_B(b)W_Y(y),
\]

in the small-reflected endpoint geometry `AB asy N`, `Y=o(N)`.

Let `d=(a,y)`. On nonzero Möbius support, `a,y` are squarefree. If a solution exists then `d|N`; write

\[
a=dm,\qquad y=dn,\qquad K=N/d,
\]

so `(m,n)=1` and

\[
mb+n=K.
\]

Also `mu(a)mu(y)=mu(m)mu(n)` because `d,m,n` are pairwise coprime on the nonzero support.

Choose a fixed smooth `Phi` supported in `(1/2,3/2)` with `Phi(1)=1`, and set

\[
F_{m,n}(t)=W_B(t/B)\log t\;\Phi((K-mt)/n).
\]

On the progression `mt congruent K (mod n)`, the quantity `(K-mt)/n` is an integer, so the support of `Phi` forces it to equal exactly 1. Therefore

\[
\sum_{t\equiv K\bar m\;(n)} F_{m,n}(t)
\]

is exactly the original equality slice for these fixed `m,n`; no spurious quotient survives.

Poisson modulo `n` gives

\[
\sum_{t\equiv K\bar m\;(n)}F_{m,n}(t)
=\frac1n\sum_{h\in\mathbb Z}
\widehat F_{m,n}(h/n)e(hK\bar m/n).
\]

With `u=(K-mt)/n`, the Fourier integral contributes the center phase
`e(-hK/(mn))`, a Jacobian `n/m`, and a smooth amplitude of natural `u`-scale 1. Hence the total scalar is `1/m`. Elementary reciprocity

\[
\frac{\bar m}{n}-\frac1{mn}\equiv-\frac{\bar n}{m}\pmod1
\]

turns the oscillatory phase into

\[
\boxed{e(-K h\bar n/m)}.
\]

This is a genuine trilinear Kloosterman-fraction family. The averaging variable created before any theorem/Cauchy step is `h`, with natural length

\[
H\asymp m\asymp A/d.
\]

The fixed target appears only as the nonzero phase parameter `theta=-K=-N/d`; no average over targets is introduced.

The reciprocity identity was independently sanity-checked computationally for all coprime `2<=m,n<30`.

## Primary theorem audit

### Bettin–Chandee

Primary local archive: `literature/bettin_chandee_1502.00769_source`, independently decompressed in memory.

S. Bettin and V. Chandee, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769.

- Theorem 1 (arXiv PDF p.2): arbitrary coefficients on dyadic intervals in
  `sum alpha_m beta_n nu_a e(theta a bar(m)/n)`, `(m,n)=1`, `theta != 0`.
- Remark 1: allows a controlled smooth phase perturbation by partial summation.
- Their proof records the stronger intermediate bound later referred to as equation (7.2), before symmetrization to the displayed Theorem 1.

### Wright current-source check

Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177v2, 7 Aug 2026, Theorem 2.1 (p.4).

For

\[
\mathcal B(M,N,A;R)=
\sum_{a\asymp A,m\asymp M,n\asymp N\atop(m,nR)=1}
\alpha_m\beta_n\nu_a
 e(\vartheta a\bar m/(nR)),
\]

with arbitrary coefficients, `M << N^2`, and polynomially bounded `R`, Wright proves

\[
\ll M^\varepsilon\|\alpha\|\|\beta\|\|\nu\|
(AMN)^{1/2}R^{1/4}
\left(1+\frac{|\vartheta|A}{MN}\right)^{1/4}
\left(
N^{-1/8}
+\frac{R^{1/8}N^{1/8}}{M^{1/4}}
+\frac{M^{1/10}}{R^{3/20}A^{1/20}N^{3/20}}
+\frac{N^{3/20}}{A^{3/20}M^{1/5}}
+\frac{N^{3/8}}{M^{1/2}}
\right).
\]

The paper explicitly states that `R=1` is Bettin–Chandee equation (7.2). G279 has `R=1`; therefore no gain from Wright's new partially-fixed-modulus parameter is claimed. Wright is used as a current primary cross-check of the exact BC intermediate form.

## Parameter map and coefficient norms

For a fixed gcd `d|N`, map the exact Poisson family to Wright/BC with `R=1` as follows:

- theorem phase-sum length `A_th = H asy A/d` (`h`);
- theorem reciprocal variable `M_th asy Y/d` (`n`);
- theorem denominator variable `N_th asy A/d` (`m`);
- `theta=-N/d`;
- Poisson prefactor/Jacobian gives coefficient `mu(m)/m` in the denominator variable.

The `L^2` norm product is, up to logarithmic/smooth-separation factors,

\[
(Y/d)^{1/2}\,(d/A)^{1/2}\,(A/d)^{1/2}
=(Y/d)^{1/2}.
\]

The conductor factor is

\[
\frac{|\vartheta|A_{th}}{M_{th}N_{th}}
\asymp \frac{N}{Y},
\]

independent of `d`.

The theorem condition `M_th << N_th^2` is `Yd << A^2`. In the positive region below, `Y<A` and `d<=Y`, so it holds uniformly. Gcd aggregation is harmless at `N^{o(1)}` scale; the theorem terms carry nonpositive powers of `d`, and `d=1` is the worst exponent.

## Exponent computation

Write

\[
A=N^\alpha,\qquad Y=N^\gamma,
\qquad AB\asymp N,
\qquad \alpha\ge1/2+o(1).
\]

For `d=1`, inserting the norm product and the large conductor factor into the five Wright/BC terms gives

\[
E_1=\frac14+\frac78\alpha+\frac34\gamma,
\]
\[
E_2=\frac14+\frac98\alpha+\frac12\gamma,
\]
\[
E_3=\frac14+\frac45\alpha+\frac{17}{20}\gamma,
\]
\[
E_4=\frac14+\alpha+\frac{11}{20}\gamma,
\]
\[
E_5=\frac14+\frac{11}{8}\alpha+\frac14\gamma.
\]

On `alpha>=1/2` inside the strict polygon

\[
\boxed{11\alpha+2\gamma<6},
\]

`E_5` is the binding term and all five exponents are `<1`. This was independently grid-checked. Representative points:

- `(alpha,gamma)=(1/2,0)`: maximum exponent `15/16`;
- `(1/2,1/5)`: maximum `79/80`;
- `(1/2,1/4)`: `E_5=1` exactly;
- `(6/11,0)`: `E_5=1` exactly.

Thus any compact subregion `11 alpha + 2 gamma <= 6-delta` has a fixed power saving; the fifth term gives at least `N^{-delta/8}` before the harmless `N^epsilon log^O(1)N` losses.

Equivalently, the dominant scale bound is

\[
S^{h\ne0}_{A,B,Y}(N)
\ll_{\varepsilon}
N^{\varepsilon}(\log N)^C
N^{1/4}A^{11/8}Y^{1/4}
\]

inside this region, with the other four theorem terms smaller.

## Zero mode

The `h=0` term retains the scalar `1/m`. Trivially, for fixed `d`,

\[
|S^{h=0}_{A,B,Y;d}|
\ll (\log N)
\sum_{m\asymp A/d}\sum_{n\asymp Y/d}\frac1m
\ll (Y/d)\log N.
\]

Summing `d|N` gives `Y N^{o(1)} log N`, which is far below `N/log N` throughout the positive polygon (in particular `gamma<1/4` at the square-root edge). Hence the result removes the **whole smooth dyadic endpoint block**, not merely its nonzero modes.

## Recombination and fixed-N obstruction

There are only polylogarithmically many smooth dyadic/phase-separation blocks. On a compact subpolygon with fixed power margin, taking absolute values only **after** the local theorem therefore loses only powers of `log N` and preserves `o(N/log N)`.

Outside this region this theorem attachment stops. On

\[
11\alpha+2\gamma=6
\]

the fifth published-theorem contribution is `N^{1+o(1)}`, so it does not prove the required logarithmic saving; beyond the line it loses a power.

A wholesale product compression also does not solve the rest. Filling back the already-controlled small-`a` part gives the exact `q=1` identity

\[
\sum_{dk+y=N}\mu(d)\mu(y)\log k
=\sum_{x+y=N}\Lambda(x)\mu(y),
\]

using `Lambda=mu*log`. Thus the remaining macroscopic-reflected material collapses back to the fixed-target prime–Möbius / q=1 selector face, with no new averaging parameter. This is precisely the obstruction required to be stated rather than hidden by a coordinate change.

## Classification

- Exact quotient-isolating congruence/Poisson transform: **proved algebraically**.
- Genuine pre-Cauchy averaging variable: `h`, length `A/d`.
- Published-theorem attachment: **positive partial region** `11 alpha+2 gamma<6` with fixed margin.
- Boundary `11 alpha+2 gamma=6`: **theorem near-miss**, no `o(N/log N)` from this input.
- Remaining post-BV affine two-Möbius core: **open**.
- Goldbach conjecture: **OPEN**.

## Freeze / integrity

- Frozen `RESULT.md` SHA-256: `551181be54df5085c4c46b2b0a8ddba565da002758a5a8d2269091bc5e94a4c5`.
- Freeze rule: `RESULT.md` is not modified after this digest was computed.
- Write-scope validation: pre-write baseline had no `outputs/G279`; post-write child tree contains exactly `RESULT.md` and `TRACE.md`.
- Scoped git status: `?? outputs/G279/`. Global workspace status was already non-clean from concurrent project activity before G279 writes and is not attributed to this child.
