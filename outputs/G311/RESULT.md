# G311 RESULT — full-selector circle method: q-cross cancellation is only the exclusion projector

Date: 2026-08-30
Durable child: `goldbach-g311-260830`
Logical session: `s_71e421abd267e23aa1054d48`

## Verdict

**Negative method certificate, with two reusable exact lemmas.**

Redoing the circle method for the **single full signed selector aggregate**, without triangle-summing the `q` pieces, shows exactly where the selector cancellation goes.

Let
\[
\mathcal P_R(N)=(\Lambda\oplus\nu_R)(N),
\qquad
\nu_R(y)=\mu(y)1_{s_R(y)\le R},
\qquad
R=\exp((\log\log(3N))^3),
\]
and let Route118 write `\nu_R=c_R*\mu`. The full selector Fourier factor is
\[
V_R(\alpha)=\sum_q c_R(q)M_{N/q}(q\alpha).
\]
If the `q` sum is preserved with all signs and recombined exactly, then
\[
\boxed{
V_R(\alpha)
=\sum_{y<N\atop s_R(y)\le R}\mu(y)e(\alpha y).
}
\tag{1}
\]
Thus the `q>R` band does have exact cross-`q` cancellation, but its entire role is to cancel the `q=1` coefficient on **selector-excluded** fibers. On every retained fiber `s_R(y)\le R`, there is no live nonzero `q>1` correction at all: the coefficient is simply `\mu(y)` from `q=1`.

This kills the hoped-for integrand-level use of Route120/123 moments. More generally, for any q-multiplier `w(q)`, the exact coefficient
\[
K_w(y)=\sum_{q\mid y}c_R(q)\mu(y/q)w(q)
\]
satisfies
\[
\boxed{s_R(y)\le R\implies K_w(y)=w(1)\mu(y).}
\tag{2}
\]
In particular for `w_t(q)=q^{-t}`, every positive log-q derivative vanishes on the retained support. Route123's first derivative `D_R(y)` therefore lives entirely on the excluded boundary `R<s_R(y)\le R^2`; it does not suppress the live retained spectrum.

The same conclusion survives exact quadraticization. Without any q-triangle inequality,
\[
\boxed{
\|V_R\|_2^2
=\sum_{q_1,q_2}c_R(q_1)c_R(q_2)
\sum_{q_1m_1=q_2m_2<N}\mu(m_1)\mu(m_2)
=\sum_{y<N}\nu_R(y)^2.
}
\tag{3}
\]
So preserving every q-cross term in `L^2` collapses to the **positive density of retained squarefree coefficients**, not a small selector norm.

Using G267's already-proved logarithmic-major-arc evacuation, this yields a new minor-arc floor
\[
\boxed{
\int_{\mathfrak m_K}|V_R(\alpha)|^2\,d\alpha
\gg \frac{N}{\log N}
}
\tag{4}
\]
for every fixed logarithmic major-arc parameter `K` and all sufficiently large `N`.

Therefore the full-selector circle method does not turn Route120's harmonic zero or Route123's first-log boundaryization into a minor-arc norm saving. A joint, non-separable theorem for the mixed integral `\int_{\mathfrak m_K}A V_R e(-N\alpha)` remains logically possible, but the natural strategy “keep the exact q signs, then prove the selector Fourier factor is small in minor-arc norm” is rigorously blocked.

Goldbach remains **OPEN**.

## Averaging source

The exact circle identity is
\[
\boxed{
\mathcal P_R(N)
=\int_0^1 A(\alpha)V_R(\alpha)e(-N\alpha)\,d\alpha,
}
\tag{5}
\]
where
\[
A(\alpha)=\sum_{n<N}\Lambda(n)e(\alpha n),
\qquad
V_R(\alpha)=\sum_{y<N}\nu_R(y)e(\alpha y).
\]
The `\alpha` integral extracts one prescribed Fourier coefficient; it does **not** average the Goldbach target `N`.

G267 proves that for the standard logarithmic major arcs
\[
\mathfrak M_K
=\bigcup_{s\le L^K,(a,s)=1}
\left\{|\alpha-a/s|\le L^K/(sN)\right\},
\]
for every fixed `A,K>0`,
\[
\sup_{\mathfrak M_K}|V_R(\alpha)|\ll_{A,K}NL^{-A}
\tag{6}
\]
and hence the major-arc contribution to (5) is arbitrary-log negligible.

The only external averaging theorem underlying that established major-arc lemma is the Möbius Bombieri–Vinogradov theorem of Murty–Vatwani Proposition 3 / Siebert–Wolke Corollary 1. Its averaging variable is the **progression modulus**; it maximizes over all residue classes and all endpoints. It does not average `N`.

In the new G311 minor-arc analysis, no external averaging theorem is introduced. Exact orthogonality/Parseval is used after preserving all q-cross terms.

## Fixed-N audit

Fixing `N` remains fully adversarial.

The full q-aggregate cannot be viewed as a reservoir of independent q-oscillation after exact recombination. Grouping by `y=qm` gives
\[
\sum_{q\mid y}c_R(q)\mu(y/q)=\nu_R(y).
\]
Route121's support gap then has the following spectral consequence:

- retained fiber `s_R(y)\le R`: only `q=1` is live, so the Fourier coefficient is `\mu(y)`;
- excluded fiber `s_R(y)>R`: `q>R` terms cancel the `q=1` coefficient exactly, so the Fourier coefficient is zero.

Hence all selector q-cross cancellation is a **coefficientwise exclusion projector**. It does not leave a second q-family on retained fibers that could be exploited against the fixed target.

The Route120 harmonic moment
\[
\sum_q c_R(q)/q=O_A(L^{-A})
\]
is therefore not a pointwise minor-arc identity for (1). The actual q-kernel `M_{N/q}(q\alpha)` is discontinuous in q through its endpoint and through the dilation `q\alpha`; on minor arcs it is not a smooth function of `\log q/L`. A Taylor expansion based on Route120 is not legal.

Route123 avoids that illegality by taking an exact divisor-localized first q-log moment. But (2) shows more: on every retained fiber the q-tilted coefficient is **constant in the tilt parameter**, so every positive log-q derivative vanishes there. The first derivative only measures the selector-exclusion boundary.

Thus the full-selector circle method has not created a new long family which neutralizes fixed `N`.

## Quantitative ledger

Write `L=\log N`.

### 1. Exact q-cross energy

Preserving all signs gives
\[
\begin{aligned}
\|V_R\|_2^2
&=\sum_{q_1,q_2}c_R(q_1)c_R(q_2)
\sum_{q_1m_1=q_2m_2<N}\mu(m_1)\mu(m_2)\\
&=\sum_{y<N}
\left(\sum_{q\mid y}c_R(q)\mu(y/q)\right)^2\\
&=\sum_{y<N}\nu_R(y)^2.
\end{aligned}
\tag{7}
\]
This is the exact answer to “does q-cross cancellation survive after squaring?”: **yes**, but it only zeros selector-excluded fibers.

Finite exact checks:

- `R=5, N=120`: both sides of (7) are `63`;
- `R=7, N=180`: both are `95`;
- `R=10, N=240`: both are `134`.

The selector convolution identity and Route123 support condition were also finite-checked for `y\le500` at `R=5,7,10`, with zero failures. Direct Fourier recombination at several rational frequencies agreed numerically to better than `10^{-13}`.

### 2. Full and minor selector `L^2` floors

Every prime `p>R` is selector-retained, because `s_R(p)=1`. Hence
\[
\|V_R\|_2^2\ge\pi(N)-\pi(R).
\]
The elementary central-binomial estimate gives `\pi(x)\gg x/\log x`; since `R=N^{o(1)}`, `\pi(R)\le R=o(N/L)`. Therefore
\[
\boxed{\|V_R\|_2^2\gg N/L.}
\tag{8}
\]

G267 gives (6), while
\[
\operatorname{meas}(\mathfrak M_K)\ll L^{2K}/N.
\]
Taking an arbitrarily strong logarithmic saving in (6),
\[
\int_{\mathfrak M_K}|V_R|^2=o(N/L).
\]
Subtracting from (8) yields the new proved lemma
\[
\boxed{
\|V_R\|_{L^2(\mathfrak m_K)}
\gg \frac{\sqrt N}{\sqrt L}.
}
\tag{9}
\]

### 3. What separate-factor Cauchy would actually need

Elementary Chebyshev bounds give
\[
\sum_{n<N}\Lambda(n)\ll N,
\qquad
\|A\|_2^2=\sum_{n<N}\Lambda(n)^2\ll NL.
\]
Thus a standard separate-factor estimate
\[
\left|\int_{\mathfrak m_K}A V_Re(-N\alpha)\right|
\le \|A\|_2\|V_R\|_{2,\mathfrak m_K}
\]
would require
\[
\boxed{
\|V_R\|_{2,\mathfrak m_K}
=o\!\left(\frac{\sqrt N}{L^{3/2}}\right)
}
\tag{10}
\]
to reach the target `o(N/L)` using the standard/global prime `L^2` norm.

But the true full-selector minor norm satisfies (9), larger than (10) by a factor `L`.

So exact q-cross cancellation does **not** produce the needed selector-side minor-arc norm. This is stronger than G267's earlier localized-q norm failure because no q-localization or positive q-Cauchy is used here.

The result does **not** prove the mixed integral large. A theorem exploiting joint phase correlation between `A` and the restricted Möbius transform (1), without separating their norms, is still open.

## Primary-source ledger

### Murty–Vatwani / Siebert–Wolke Möbius Bombieri–Vinogradov

Primary source independently checked: M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. **33** (2018), 111–123, **Proposition 3, p.115**, explicitly attributed there to Corollary 1 of H. Siebert and D. Wolke, *Über einige Analoga zum Bombierischen Primzahlsatz*, Math. Z. **122** (1971), 327–341.

The proposition states: for every fixed `A>0`, there is `B=B(A)` such that
\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{a\pmod q}\max_{y\le x}
\left|\sum_{n\le y\atop n\equiv a\,(q)}\mu(n)\right|
\ll_A x(\log x)^{-A}.
\]

Hypothesis/uniformity audit:

- coefficient: raw Möbius `\mu(n)`;
- modulus range: `q\le x^{1/2}/(\log x)^B`;
- residues: maximum over **all** residue classes, so nonprimitive classes are allowed;
- endpoints: maximum over every `y\le x`;
- averaging variable: progression modulus `q`;
- Goldbach target: not averaged; in G267 the fixed `N` enters only through permitted residue choices;
- G311 use: only through the already-established G267 major-arc bound (6).

No external minor-arc theorem is used in G311. The prime-count and Chebyshev estimates needed for (8)–(10) are obtained by standard elementary central-binomial arguments and are recorded in `TRACE.md`.

## Reusable statement

### Proposition G311.A — selector spectral projector / moment no-go

For every `\alpha`,
\[
V_R(\alpha)=\sum_q c_R(q)M_{N/q}(q\alpha)
=\sum_{s_R(y)\le R}\mu(y)e(\alpha y).
\]
More generally, for any multiplier `w(q)`, if
\[
K_w(y)=\sum_{q\mid y}c_R(q)\mu(y/q)w(q),
\]
then
\[
s_R(y)\le R\implies K_w(y)=w(1)\mu(y).
\]
Hence every q-moment deformation with `w(1)=1` leaves all retained coefficients unchanged. In particular all positive log-q derivatives of the tilt `w_t(q)=q^{-t}` vanish on retained fibers. Route120/123 q-moments can only modify the selector-excluded side of the projector unless some new transformation first introduces genuine q-dependence on retained fibers.

### Proposition G311.B — full-selector minor-arc L2 floor

For any fixed `K>0`, with G267's logarithmic major arcs `\mathfrak M_K` and minor arcs `\mathfrak m_K`,
\[
\boxed{
\int_{\mathfrak m_K}|V_R(\alpha)|^2d\alpha\gg N/\log N.
}
\]
This lower bound already includes all q-cross cancellation exactly. Therefore no approach whose selector-side objective is a separate minor-arc estimate
\[
\|V_R\|_{2,\mathfrak m_K}=o(\sqrt N/\log^{3/2}N)
\]
can work; that required bound is false by a full logarithmic factor.

### Remaining theorem interface

After logarithmic major-arc evacuation, the only logically live circle-method route is a **joint signed fixed-target minor-arc theorem** for
\[
\boxed{
\int_{\mathfrak m_K}A(\alpha)
\left(\sum_{s_R(y)\le R}\mu(y)e(\alpha y)\right)
e(-N\alpha)d\alpha
=o(N/\log N),
}
\]
proved without separating the factors into ordinary positive norms and without importing an average over `N`. Selector moments alone do not supply such a theorem.

## Goldbach

**OPEN.** G311 does not prove binary Goldbach. It gives a full-aggregate, non-localized obstruction certificate: exact q-cross cancellation is only the selector exclusion projector, and the resulting full selector Fourier factor retains minor-arc `L^2` mass `\gg N/\log N`.
