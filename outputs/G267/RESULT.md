# G267 RESULT — logarithmic major arcs evacuate; the hard q=1 two-Möbius slice moves intact to the minor arcs

Date: 2026-08-30  
Durable child: `goldbach-g267-260830`  
Logical session: `s_9ff6d9d049f3167b09f92972`  
Session run: `r_e85f25f44176ac4d93503272`

## Verdict

**Positive lemma + negative certificate.** A fresh circle-method decomposition gives a real new partial result: for every fixed `K,A>0`, the standard logarithmic major arcs with rational denominator `s<=(log N)^K` contribute

\[
\boxed{O_{A,K}(N(\log N)^{-A})}
\]

to the reflected prime-selector face

\[
\mathcal P_R(N)=(\Lambda\oplus\nu_R)(N),
\qquad
R=\exp((\log\log(3N))^3).
\]

The proof uses the exact selector compression `nu_R=c_R*mu`, Route118's reciprocal coefficient/tail bounds, and the all-residue maximal Möbius Bombieri–Vinogradov theorem on the **reduced circle denominator** `s/(s,q)`.

This does **not** close the problem. The q=1 selector atom is itself arbitrary-log negligible on those major arcs, so its entire fixed-target two-Möbius correlation is pushed onto the minor arcs. After the already-certified square-root Möbius-BV collar removal, the q=1 minor-arc contribution is exactly the master obstruction

\[
\sum_{dk+m=N\atop d>N^{1/2}(\log N)^{-B}}
\mu(d)\mu(m)\log k
\]

up to `O_A(N log^{-A}N)`. Consequently ordinary Fourier norm pairs and any minor-arc theorem stable under ordinary `q` localization do not bypass the fixed-`N` obstruction.

Goldbach remains open.

---

## Averaging source

The exact Fourier identity

\[
\mathcal P_R(N)
=
\int_0^1 A(\alpha)V_R(\alpha)e(-N\alpha)\,d\alpha,
\]

with

\[
A(\alpha)=\sum_{n<N}\Lambda(n)e(\alpha n),
\qquad
V_R(\alpha)=\sum_{m<N}\nu_R(m)e(\alpha m),
\]

does **not** average the Goldbach target: `e(-N alpha)` extracts one fixed Fourier coefficient.

The only external averaging input used in the new major-arc lemma is Murty–Vatwani Proposition 3 (ultimately Siebert–Wolke): it averages over **progression moduli** and maximizes over all residue classes and all endpoints. Therefore the residue class may be `N`-dependent; no average over `N` is taken.

On a major arc

\[
\alpha=a/s+\beta,
\]

a selector dilation `q` produces the reduced Möbius phase denominator

\[
\boxed{s_q=s/(s,q)}.
\]

That `s_q` is the modulus to which the Möbius-BV theorem is applied.

---

## Fixed-N audit

The selector support gap

\[
c_R(q)=0\qquad(2\le q\le R)
\]

is in the **convolution/dilation variable `q`**, not in the circle denominator `s`. A surviving `q>R` term can resonate on a small rational arc because `q a/s` reduces modulo `s/(s,q)`. Thus it is illegal to claim that the selector has no small-denominator major arcs merely from `c_R(2)=...=c_R(R)=0`.

The correct calculation carries every surviving `q` through the major arc. It succeeds for `s<=(log N)^K`, but once the major arcs are removed the q=1 minor coefficient is

\[
\boxed{
\int_{\mathfrak m_K}A(\alpha)M_N(\alpha)e(-N\alpha)d\alpha
=
\sum_{dk+m=N}\mu(d)\mu(m)\log k
+O_{A,K}(N\log^{-A}N),
}
\]

where

\[
M_N(\alpha)=\sum_{m<N}\mu(m)e(\alpha m).
\]

After Route111/118's q=1 collar deletion this becomes the fixed-target hard slice with `d>N^{1/2}L^{-B}`. Hence fixing `N` is still fatal for the ordinary localized minor-arc route: no new target-averaging variable has appeared.

A bespoke theorem for the **single complete signed `c_R(q)` aggregate** could still exploit cancellation between q=1 retained shares and q>R correction terms on different additive shares. This result does not rule that out.

---

## Quantitative ledger

Write `L=log N`, `ell=log log(3N)`.

### Selector arithmetic

Route118 supplies

\[
\nu_R=c_R*\mu,
\qquad
\sum_q\frac{|c_R(q)|}{q}\ll(\log R)^2=\ell^6,
\]

and, for any requested fixed logarithmic saving, a truncation

\[
Q_*=\exp(O_A(\ell^4))=N^{o(1)}
\]

with arbitrary-log-small reciprocal tail.

Thus

\[
V_R(\alpha)=\sum_{q<N}c_R(q)M_{N/q}(q\alpha).
\]

For `q<=Q_*`, the Möbius length is

\[
X_q=N/q=N^{1-o(1)}.
\]

### Major arcs

Fix `K` and let

\[
Q_0=L^K,
\qquad
\mathfrak M_K
=
\bigcup_{s\le Q_0,(a,s)=1}
\left|\alpha-a/s\right|
\le Q_0/(sN).
\]

The total measure is

\[
\operatorname{meas}(\mathfrak M_K)\ll Q_0^2/N.
\]

For `alpha=a/s+beta` and a selector dilation `q`, reduce `aq/s` to denominator

\[
s_q=s/(s,q)\le Q_0.
\]

Abel summation of the residual phase `e(q beta m)` costs `O(Q_0)`, and summing the `s_q` residue classes costs at most another `Q_0`. Murty–Vatwani Proposition 3 therefore yields, for arbitrary fixed `C`,

\[
|M_{X_q}(q\alpha)|
\ll_C
Q_0^2X_qL^{-C}.
\]

Summing `c_R(q)` with the reciprocal norm and truncation gives

\[
\boxed{
\sup_{\alpha\in\mathfrak M_K}|V_R(\alpha)|
\ll_{A,K}NL^{-A}.
}
\]

Since trivially `|A(alpha)|<=NL`, one obtains

\[
\boxed{
\int_{\mathfrak M_K}A(\alpha)V_R(\alpha)e(-N\alpha)d\alpha
\ll_{A,K}NL^{-A}.
}
\]

The same proof with only the q=1 Möbius sum gives

\[
\int_{\mathfrak M_K}A(\alpha)M_N(\alpha)e(-N\alpha)d\alpha
\ll_{A,K}NL^{-A}.
\]

The proof does **not** extend by the same bookkeeping to denominators as large as `R`: the residue/variation cost becomes `R^{O(1)}`, larger than any fixed logarithmic saving.

### Minor-arc norm pairs

Parseval and `|nu_R|<=1` give

\[
\|V_R\|_2\le\sqrt N.
\]

Trivially `Lambda(n)<=L`, so

\[
\|A\|_2\le\sqrt N\,L.
\]

Hence direct Cauchy gives only

\[
\left|\int_{\mathfrak m_K}AV_Re(-N\alpha)d\alpha\right|
\le NL,
\]

while the target is

\[
\boxed{o(N/L).}
\]

So the elementary `L^2 x L^2` route misses by two logarithms.

The endpoint Hölder requirements are sharper:

\[
\|V_R\|_1\le\sqrt N
\quad\Longrightarrow\quad
\boxed{
\sup_{\mathfrak m_K}|A(\alpha)|
=o(\sqrt N/L)
}
\]

would be needed for an `L^infinity x L^1` closure, whereas

\[
\|A\|_1\le\sqrt N\,L
\quad\Longrightarrow\quad
\boxed{
\sup_{\mathfrak m_K}|V_R(\alpha)|
=o(\sqrt N/L^2)
}
\]

would be needed for the reversed pair. Thus norm-only closure needs essentially square-root pointwise cancellation in one full Fourier factor, plus a logarithmic margin.

### Bilinear lengths after q=1 collar deletion

Expanding `Lambda=mu*log` gives the exact q=1 equation

\[
dk+m=N.
\]

The certified Type-I collar is

\[
d\le D=N^{1/2}L^{-B}.
\]

The survivor has

\[
d>D,
\qquad
k<N/d<N^{1/2}L^B,
\]

with no lower bound forcing `k` near the square root. In particular highly unbalanced `k=O(1)` slices survive, exactly as Route117 warns.

---

## Primary-source ledger

### Murty–Vatwani / Siebert–Wolke Möbius Bombieri–Vinogradov

**Source checked:** M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. **33** (2018), 111–123, **Proposition 3, p.115**, explicitly attributed there to Corollary 1 of H. Siebert and D. Wolke, *Über einige Analoga zum Bombierischen Primzahlsatz*, Math. Z. **122** (1971), 327–341.

**Statement used:** for every fixed `A>0` there is `B=B(A)` such that

\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{a\pmod q}\max_{y\le x}
\left|
\sum_{n\le y,\ n\equiv a\ (q)}\mu(n)
\right|
\ll_A x(\log x)^{-A}.
\]

**Uniformity audit:**

- modulus range: `q<=x^{1/2}/log^B x`;
- residues: maximum over **all** `a mod q`, not only primitive residues;
- endpoint: maximum over `y<=x`;
- coefficient: raw Möbius `mu(n)`;
- added weight here: only `e(q beta n)`, introduced by Abel summation; its total variation on the logarithmic major arcs is `O((log N)^K)` and is paid explicitly;
- fixed/averaged target: the theorem does not average Goldbach targets; in this application `N` appears only through the chosen residue class, which the theorem allows uniformly.

No prime minor-arc theorem is invoked in G267. The minor-arc failure thresholds above are norm requirements, not claims imported from an external prime exponential-sum bound.

---

## Reusable statement

### Lemma (logarithmic major-arc evacuation for the reflected selector)

Assume the certified Route118 identities and reciprocal-tail bounds for `c_R`, and the Murty–Vatwani maximal all-residue Möbius BV theorem. For every fixed `A,K>0`, define `M_K` by denominators `s<=(log N)^K` and widths `(log N)^K/(sN)`. Then

\[
\boxed{
\sup_{\alpha\in\mathfrak M_K}|V_R(\alpha)|
\ll_{A,K}N(\log N)^{-A}
}
\]

and consequently

\[
\boxed{
\int_{\mathfrak M_K}A(\alpha)V_R(\alpha)e(-N\alpha)d\alpha
\ll_{A,K}N(\log N)^{-A}.
}
\]

### No-go (ordinary localized circle method)

For the q=1 selector atom,

\[
\boxed{
\int_{\mathfrak m_K}A(\alpha)M_N(\alpha)e(-N\alpha)d\alpha
=
\sum_{dk+m=N,\ d>N^{1/2}L^{-B}}
\mu(d)\mu(m)\log k
+O_A(NL^{-A}).
}
\]

Therefore any proposed minor-arc theorem that is stable under ordinary selector-`q` localization, or any proof that estimates q pieces separately, must in particular prove the fixed-target two-Möbius hard slice at `o(N/L)` scale. Fourier decomposition has not supplied an average in `N`; it has only moved the obstruction from physical coordinates to the minor arcs.

A theorem for the one fixed, nonlocal signed `c_R(q)` aggregate is not excluded by this no-go and remains a logically valid research target.

---

## Goldbach

**OPEN.** G267 proves a logarithmic-major-arc lemma and isolates a precise minor-arc no-go for ordinary localized/norm methods. It does not establish binary Goldbach.
