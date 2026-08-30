# G267 TRACE — fresh circle-method attack on the reflected prime-selector face

Date: 2026-08-30
Durable child: `goldbach-g267-260830`
Logical session: `s_9ff6d9d049f3167b09f92972`
Session run: `r_e85f25f44176ac4d93503272`
Role: research

Scope discipline: I did not read `G268`. All project writes made by this child are confined to `outputs/G267/`. No Lean/lake command and no push were used.

## 0. Sources read before the attack

Project/protocol sources read independently:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G267.md`;
- `synthesis/PARENT_ROUTE_116_centered_nonboundary_prime_selector_candidate.md`;
- `synthesis/PARENT_ROUTE_118_selector_compression_and_two_sign_TypeII_target.md`;
- `synthesis/PARENT_ROUTE_120_selector_zero_moment_but_first_log_moment_revives.md`;
- `synthesis/PARENT_ROUTE_121_q1_selector_projection_and_centered_core_unification.md`;
- `synthesis/PARENT_ROUTE_111_centered_Mobius_BV_square_root_collar.md`;
- `synthesis/PARENT_ROUTE_117_affine_two_Mobius_TypeII_core.md`;
- `synthesis/PARENT_ROUTE_122_quantitative_polynomial_uniformity_near_miss.md`.

Primary source checked independently:

- M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), 111–123, Proposition 3 on p.115, citing Corollary 1 of H. Siebert and D. Wolke, Math. Z. 122 (1971), 327–341. The displayed proposition is the maximal all-residue Möbius Bombieri–Vinogradov estimate used below.

A small finite Python sanity check (not a proof) verified for `R=3,5,7,10` and `n<=100` that `nu_R=c_R*mu` exactly and `c_R(q)=0` for `2<=q<=R`; a discrete Fourier coefficient check at `N=60,R=5` matched the physical convolution to `2.8e-14` numerical error.

## 1. Exact Fourier representation

Put

\[
L=\log N,
\qquad
R=\exp((\log\log(3N))^3),
\qquad
e(t)=e^{2\pi i t}.
\]

Define

\[
A(\alpha)=\sum_{1\le n<N}\Lambda(n)e(\alpha n),
\qquad
V_R(\alpha)=\sum_{1\le m<N}\nu_R(m)e(\alpha m).
\]

Fourier orthogonality gives exactly

\[
\boxed{
\mathcal P_R(N)
=(\Lambda\oplus\nu_R)(N)
=\int_0^1 A(\alpha)V_R(\alpha)e(-N\alpha)\,d\alpha.
}
\tag{1.1}
\]

No averaging in `N` has been introduced: the factor `e(-N alpha)` extracts one fixed Fourier coefficient.

Route118 gives

\[
\nu_R=c_R*\mu,
\qquad
c_R(q)=0\quad(2\le q\le R),
\qquad
\sum_q\frac{|c_R(q)|}{q}\ll(\log R)^2.
\tag{1.2}
\]

Hence, with

\[
M_X(\theta)=\sum_{1\le m<X}\mu(m)e(\theta m),
\]

we have the exact dilation expansion

\[
\boxed{
V_R(\alpha)=\sum_{q<N}c_R(q)M_{N/q}(q\alpha),
}
\tag{1.3}
\]

with harmless floor conventions at `N/q`.

### First guardrail: selector q is not a circle denominator

The exact support gap `c_R(q)=0` for `2<=q<=R` is **not** the statement that `V_R(alpha)` has no major arcs of denominator `2,...,R`. On a rational phase `alpha=a/s`, a surviving dilation `q>R` contributes `M_{N/q}(aq/s)` and may reduce to a small denominator

\[
\frac{s}{(s,q)}.
\]

Therefore it would be illegal to identify Route118's convolution variable `q` with the circle-method rational denominator `s` and simply delete low-denominator arcs. The high-`q` terms must be carried through the major-arc calculation.

## 2. A positive lemma: logarithmic major arcs are evacuated

Fix `K>0` and set

\[
Q_0=L^K.
\]

Use the standard logarithmic major arcs

\[
\mathfrak M_K
=
\bigcup_{1\le s\le Q_0}
\bigcup_{(a,s)=1}
\left\{
\alpha:\left|\alpha-\frac as\right|
\le \frac{Q_0}{sN}
\right\}.
\tag{2.1}
\]

Their total measure satisfies the elementary bound

\[
\operatorname{meas}(\mathfrak M_K)
\le
\frac{2Q_0}{N}\sum_{s\le Q_0}\frac{\varphi(s)}s
\ll \frac{Q_0^2}{N}.
\tag{2.2}
\]

### 2.1 Möbius exponential sums on a dilated major arc

Let

\[
\alpha=\frac as+\beta,
\quad
s\le Q_0,
\quad
(a,s)=1,
\quad
|\beta|\le \frac{Q_0}{sN}.
\]

Take a Route118 dilation `q` in the truncated range `q<=Q_*`, where

\[
Q_*=\exp(O_C((\log\log N)^4))=N^{o(1)}
\tag{2.3}
\]

is chosen so that the reciprocal coefficient tail beyond `Q_*` is `O(L^{-C})`; this is the absolute reciprocal-tail consequence used in Route118 to prove its high-`q` truncation.

Write

\[
g=(s,q),
\qquad
s_q=s/g.
\]

Then `aq/s` reduces to a rational with denominator exactly `s_q<=Q_0`. Put `X=N/q`. Since `q<=Q_*=N^{o(1)}`, one has `X=N^{1-o(1)}` and hence, for every fixed source exponent, eventually

\[
s_q\le Q_0\le X^{1/2}(\log X)^{-B}.
\tag{2.4}
\]

Decompose the inner Möbius sum into residues modulo `s_q`:

\[
M_X(q\alpha)
=
\sum_{r\bmod s_q}e(a_qr/s_q)
\sum_{\substack{m<X\\m\equiv r\ (s_q)}}
\mu(m)e(q\beta m).
\tag{2.5}
\]

For one residue class, Abel summation costs at most

\[
1+O(|q\beta|X)
\le 1+O(Q_0/s)
\ll Q_0.
\tag{2.6}
\]

Murty–Vatwani Proposition 3 says that for every `C>0` there exists `B(C)` such that

\[
\sum_{h\le X^{1/2}/(\log X)^{B(C)}}
\max_{r\bmod h}\max_{Y\le X}
\left|
\sum_{\substack{m\le Y\\m\equiv r\ (h)}}\mu(m)
\right|
\ll_C \frac{X}{(\log X)^C}.
\tag{2.7}
\]

In particular every individual modulus in the range satisfies the same RHS. This theorem maximizes over **all** residue classes, so `r=N mod h` or any nonprimitive residue is allowed.

Summing the `s_q` residue classes in (2.5) and using (2.6) gives

\[
\boxed{
|M_X(q\alpha)|
\ll_C Q_0^2\frac{X}{L^C}
}
\tag{2.8}
\]

uniformly for `q<=Q_*` and `alpha in M_K`.

### 2.2 Sum the exact selector coefficients

Insert (2.8) into (1.3). Route118's reciprocal norm gives

\[
\sum_q\frac{|c_R(q)|}{q}\ll(\log R)^2.
\tag{2.9}
\]

Therefore the truncated part is

\[
\sum_{q\le Q_*}|c_R(q)|\,|M_{N/q}(q\alpha)|
\ll_C
NQ_0^2L^{-C}(\log R)^2.
\tag{2.10}
\]

For `q>Q_*`, use the trivial `|M_{N/q}|<=N/q` and the certified reciprocal tail. Since

\[
\log R=(\log\log(3N))^3,
\]

all fixed powers of `Q_0` and `log R` are absorbed by choosing `C` larger. Thus for every fixed `A,K`,

\[
\boxed{
\sup_{\alpha\in\mathfrak M_K}|V_R(\alpha)|
\ll_{A,K}\frac{N}{L^A}.
}
\tag{2.11}
\]

This is the fresh positive lemma from G267.

### 2.3 Major-arc contribution to the Goldbach face

Trivially

\[
|A(\alpha)|\le\sum_{n<N}\Lambda(n)\le NL.
\tag{2.12}
\]

Combining (2.2), (2.11), and (2.12), with spare powers in (2.11), gives for every fixed `A,K`

\[
\boxed{
\int_{\mathfrak M_K}
A(\alpha)V_R(\alpha)e(-N\alpha)\,d\alpha
\ll_{A,K}\frac{N}{L^A}.
}
\tag{2.13}
\]

Thus the usual logarithmic major arcs carry no Goldbach-sized main term for the reflected prime-selector face. The selector/Möbius arithmetic evacuates them to arbitrary logarithmic order.

### 2.4 Why this proof stops at logarithmic denominator size

The proof paid two factors of at most the phase denominator: one from summing residues modulo `s_q`, one from Abel variation. If `s` were enlarged all the way to `R=exp((loglog N)^3)`, that cost would be `R^{O(1)}`, which is larger than every fixed power of `log N` and cannot be absorbed by an arbitrary-*fixed*-log saving in (2.7). So (2.13) is a genuine logarithmic-major-arc lemma; this argument does not justify an `s<=R` major-arc evacuation.

## 3. The q=1 atom is itself evacuated from logarithmic major arcs

The same argument without the selector coefficient sum gives

\[
\sup_{\alpha\in\mathfrak M_K}|M_N(\alpha)|
\ll_{A,K}NL^{-A}.
\tag{3.1}
\]

Hence

\[
\boxed{
\int_{\mathfrak M_K}A(\alpha)M_N(\alpha)e(-N\alpha)\,d\alpha
=O_{A,K}(NL^{-A}).
}
\tag{3.2}
\]

On the full circle, however, expanding

\[
\Lambda(n)=\sum_{dk=n}\mu(d)\log k
\]

and using orthogonality gives exactly

\[
\boxed{
\int_0^1A(\alpha)M_N(\alpha)e(-N\alpha)\,d\alpha
=
\sum_{dk+m=N}\mu(d)\mu(m)\log k.
}
\tag{3.3}
\]

Therefore on the complementary minor arcs `m_K=[0,1]\M_K`,

\[
\boxed{
\int_{\mathfrak m_K}A(\alpha)M_N(\alpha)e(-N\alpha)\,d\alpha
=
\sum_{dk+m=N}\mu(d)\mu(m)\log k
+O_{A,K}(NL^{-A}).
}
\tag{3.4}
\]

Route118/Route111 then removes the q=1 actual-modulus collar

\[
d\le D:=N^{1/2}L^{-B}
\]

by maximal all-residue Möbius BV, leaving

\[
\boxed{
\int_{\mathfrak m_K}A(\alpha)M_N(\alpha)e(-N\alpha)\,d\alpha
=
\sum_{dk+m=N\atop d>D}\mu(d)\mu(m)\log k
+O_A(NL^{-A}).
}
\tag{3.5}
\]

(up to the already-certified harmless endpoint choices and spare logarithms).

This is exactly the fixed-target two-Möbius master obstruction in circle coordinates. The logarithmic major arcs do not soften it; they remove themselves and leave the hard q=1 correlation on the minor arcs.

## 4. Minor-arc norm ledger

The full selector factor satisfies by Parseval

\[
\|V_R\|_2^2
=\sum_{m<N}|\nu_R(m)|^2
\le N,
\qquad
\|V_R\|_2\le N^{1/2}.
\tag{4.1}
\]

Also

\[
\|A\|_2^2
=\sum_{n<N}\Lambda(n)^2
\le NL^2,
\qquad
\|A\|_2\le N^{1/2}L.
\tag{4.2}
\]

Therefore the direct `L^2 x L^2` minor-arc estimate gives only

\[
\boxed{
\left|\int_{\mathfrak m_K}AV_Re(-N\alpha)\right|
\le NL,
}
\tag{4.3}
\]

whereas the required scale is

\[
o(N/L).
\]

The elementary norm route is short by **two full logarithms**.

Two endpoint Hölder choices expose the square-root barrier exactly.

Since `||V_R||_1<=||V_R||_2<=sqrt N`, the pair `L^infinity(A) x L^1(V_R)` would require

\[
\boxed{
\sup_{\alpha\in\mathfrak m_K}|A(\alpha)|
=o\!\left(\frac{\sqrt N}{L}\right)
}
\tag{4.4}
\]

to reach `o(N/L)`.

Conversely `||A||_1<=||A||_2<=sqrt N L`, so `L^1(A) x L^infinity(V_R)` would require

\[
\boxed{
\sup_{\alpha\in\mathfrak m_K}|V_R(\alpha)|
=o\!\left(\frac{\sqrt N}{L^2}\right).
}
\tag{4.5}
\]

Thus a norm-only closure needs essentially square-root pointwise cancellation in one entire Fourier factor, with an additional logarithmic margin. The major-arc lemma supplies arbitrary-log cancellation but no square-root power gain, and Parseval supplies no hidden density gain large enough to bridge the power gap.

One may phrase the same obstruction in restricted `L^2` form: keeping `||V_R||_2<=sqrt N` would require

\[
\|A\|_{L^2(\mathfrak m_K)}=o(\sqrt N/L),
\]

which is far below the elementary global scale `sqrt N L`; or symmetrically one needs `||V_R||_{L^2(m_K)}=o(sqrt N/L^2)` if no better prime norm is supplied.

## 5. Does bilinear decomposition of either factor rescue the minor arcs?

### 5.1 Decompose the prime factor

Opening `Lambda=mu*log` inside `A(alpha)` creates the bilinear phase `e(alpha dk)`. But for the q=1 selector atom, (3.4) shows that integrating over the minor arcs simply reconstructs

\[
\sum_{dk+m=N}\mu(d)\mu(m)\log k
\]

up to an arbitrary-log-small major-arc correction. After the certified square-root collar deletion this is precisely the Route111/118 hard slice.

So the bilinear variables `d,k` are real averaging variables, but they are **already the variables of the fixed-target obstruction**. Fourier integration supplies no extra average in `N`. In particular, highly unbalanced surviving sectors (`k` fixed or very small, `d` large) remain present, in agreement with Route117.

### 5.2 Decompose the selector factor

Opening `V_R` as `sum_q c_R(q)M_{N/q}(q alpha)` is exact and useful on the major arcs, but on the full coefficient it gives Route118 exactly:

\[
\sum_qc_R(q)
\sum_{dk+qm=N}\mu(d)\mu(m)\log k.
\tag{5.1}
\]

The certified support gap means an ordinary smooth/dyadic `q` localizer can isolate `q=1`. Therefore any minor-arc theorem that is uniform under such ordinary `q` localization, or any proof that estimates the `q` pieces separately before summing, must control the q=1 quantity (3.5), hence the fixed-target two-Möbius hard slice.

On selector-retained additive shares, Route121 further says every `q>R` correction vanishes termwise, so there is no same-share high-`q` cancellation against q=1 there.

### 5.3 What is not ruled out

This is **not** a proof that the one fixed signed selector aggregate (5.1) cannot exhibit cancellation between q=1 retained shares and q>R correction terms supported on different additive shares. Route121 explicitly leaves such global cross-share cancellation open.

Thus a genuinely new minor-arc theorem may still exist if it treats the complete fixed `c_R(q)` aggregate nonlocally and exploits cancellation across different additive shares. What G267 rules out is the standard localized route: major arcs + generic Fourier norms + bilinear decomposition followed by q-localized/separate estimates.

## 6. Fixed-N and averaging audit

- Fourier integration over `alpha` is not target averaging; it extracts the coefficient at the single fixed even `N`.
- The only imported averaging theorem used in the new major-arc lemma is Murty–Vatwani Proposition 3, whose averaging variable is the **progression modulus**. Its statement maximizes over every residue class and every endpoint, so the residue may depend on the fixed `N`; no average over `N` is required.
- In (2.5), the relevant modulus is the reduced circle denominator `s/(s,q)`, not the selector dilation `q` itself.
- In the minor-arc q=1 atom, no external family remains after orthogonality: the object is the fixed equation `dk+m=N`.

## 7. Quantitative outcome

New proved region:

\[
\boxed{
\text{all standard major arcs with }s\le(\log N)^K
\text{ contribute }O_{A,K}(N\log^{-A}N)
}
\]

for every fixed `A,K`, under the already-certified Route118 coefficient/tail facts and Murty–Vatwani Proposition 3.

Exact obstruction after that region is removed:

\[
\boxed{
\int_{\mathfrak m_K}A(\alpha)M_N(\alpha)e(-N\alpha)d\alpha
=
\sum_{dk+m=N,\ d>N^{1/2}L^{-B}}
\mu(d)\mu(m)\log k
+O_A(NL^{-A}).
}
\]

The target `o(N/L)` is therefore not reached by ordinary norm pairs or q-localized bilinear circle-method estimates. Goldbach remains open.

## Freeze record

RESULT.md frozen read-only after final review.

SHA-256: `d9f33d9c6933b1c63e8c26d89c2d9d5c817103f809a6794909b6c2d5de7e2ed0`.

