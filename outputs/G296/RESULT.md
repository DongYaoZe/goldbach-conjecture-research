# G296 RESULT — closest unconditional theorem to the one-toggle prime-radical correlation

Date: 2026-08-30
Status: **NEGATIVE PRIMARY-SOURCE AUDIT + exact pivotal-prime reformulation.** Goldbach remains OPEN.

## Verdict

No audited unconditional theorem controls Route123's one-toggle derivative correlation at the required every-target scale

\[
\mathcal B_1(N)=o(N)
\]

for a fixed adversarial even `N`.

The strongest near-misses divide into two classes:

- **closest correlation theorem:** Lichtman, *Averages of the Möbius Function on Shifted Primes*, Theorems 1.1 and 1.3 (QJM 73 (2022), printed pp.1–2). It genuinely gives cancellation for `mu` against primes / `Lambda` after averaging a very short family of **additive shifts**. Our `R=exp((loglog N)^3)` is long enough for its qualitative shift average. It nevertheless does not apply because the pivotal family acts by **multiplication/dilation**, `Lambda(N-qv) mu(v)`, not by `mu(n+h)` with a common base `n`.
- **closest sieve/dispersion architecture:** Yang, *Convolution-type Bombieri–Vinogradov theorem with well-factorable weights, and its applications*, arXiv:2608.13299v1, Theorems 1.1–1.2 (printed pp.3–4). It allows an external divisor-bounded signed coefficient and well-factorable dispersion, but is stated for fixed primitive residue in a multiplicative product congruence `lp≡a (mod dq)`. It neither supplies uniformity for `a=N` nor the quotient coefficient `mu(v)` in `p=N-qv`, nor the threshold-crossing pivotal weight.

So the first exact obstruction is **wrong averaging variable / coefficient geometry**, before any shortage in modulus exponent.

## 1. Exact pivotal-prime form of the Route123 boundary

Let `u_R(y)` be the full prime-power part of `y` supported on primes `<=R`, let `v_R(y)=y/u_R(y)`, and put

\[
D_R(y)=\sum_{q\mid y}c_R(q)\mu(y/q)\log q.
\]

Route123 gives

\[
D_R(y)=\mu(v_R(y))\left[
\mu(u_R(y))1_{u_R(y)\le R}\log u_R(y)
+\sum_{s\mid u_R(y),\ s\le R}\mu(s)\Lambda(u_R(y)/s)
\right]
\]

and `D_R(y)!=0` only for `R<s_R(y)<=R^2`.

On that boundary the formula can be sharpened exactly to

\[
\boxed{
D_R(y)=
\sum_{\ell\le R\atop\ell\ \mathrm{prime}}(\log\ell)
\sum_{e\ge1}
\sum_{\substack{s\le R,\ \mu^2(s)=1\\(s,\ell)=1,\ s\ell>R}}
\mu(s)\mu(v)
1_{\{y=s\ell^e v,\ P^-(v)>R\}}.
}
\tag{296.1}
\]

Indeed a nonzero term requires `u_R(y)/s=ell^e`; squarefreeness of `s` and the boundary force `(s,ell)=1` and `s<=R<s ell<=R^2`. This identifies the distinguished **pivotal prime** `ell` that crosses the radical threshold.

Using `Lambda=mu*log`, the target becomes

\[
\boxed{
\mathcal B_1(N)=
\sum_{\ell\le R}(\log\ell)
\sum_{e\ge1}
\sum_{\substack{s\le R,\ \mu^2(s)=1\\(s,\ell)=1,\ s\ell>R}}
\mu(s)
\sum_{\substack{v<N/(s\ell^e)\\P^-(v)>R}}
\mu(v)\Lambda(N-s\ell^e v).
}
\tag{296.2}
\]

This is a reusable theorem interface: a fixed-target reflected prime–Möbius correlation averaged over a threshold-crossing small-prime radical family, with both signs preserved.

A finite exact checker compared (296.1) to Route123's divisor formula for every boundary `y<=30000` at `R=3,5,7,11,13`; all five runs passed. The checker used formal prime-log coefficient vectors, so there was no floating-point equality issue.

## 2. Ranked primary-source matches and exact failures

| Rank | Primary theorem | Exact useful feature | Why it does not apply to (296.2) |
|---|---|---|---|
| 1 | J. D. Lichtman, *Averages of the Möbius Function on Shifted Primes*, Thm. 1.1 p.1; Thm. 1.3 p.2; technical Thm. 6.2, arXiv:2009.08969v2 / QJM 73 (2022) | True `mu`–prime / `mu`–`Lambda` cancellation averaged over short additive shifts; `log H/log_2 X -> infinity` is enough qualitatively | Outer average is `h` in `mu(n+h)` with common base `n`. Our outer variable is a multiplier `q=s ell^e` in `mu(v)Lambda(N-qv)`. Reindexing gives `mu((N-p)/q)` or `mu(n/q)` on a moving progression, not an additive translate. |
| 2 | Z. Yang, *Convolution-type Bombieri–Vinogradov theorem with well-factorable weights, and its applications*, Thms. 1.1–1.2 pp.3–4, arXiv:2608.13299v1 | External divisor-bounded signed `gamma_d` plus well-factorable modulus family in a prime convolution | Implied constant is for fixed residue `a`; condition `(a,dq)=1`; product congruence `lp≡a mod dq`; no `mu(v)` quotient; no threshold-crossing pivotal coefficient. |
| 3 | Yuan Wang / Pan–Ding–Wang, *Goldbach Problem* (1979 author manuscript), Thm. 2 author p.5; original Sci. Sinica 18 (1975), 599–610 | At root modulus level, arbitrary bounded long-factor coefficient `f(l)` and maximum over every primitive residue | Still controls `lp≡a mod q`, not `p=N-qv`. Primitive layer only. The arbitrary `f(l)` cannot repair the affine reflection. |
| 4 | J. D. Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, Thm. 1.7 p.4, arXiv:2309.08522 | Uniform large residue `|a|<x^{1+epsilon}` for triply well-factorable weights; exponent `(5-theta_spectral)/8`, hence `153/256` with Kim–Sarnak | Repairs the `a=N` quantifier only for plain prime AP. Still primitive, triply well-factorable, and has no quotient `mu(v)` coefficient. |
| 5 | Maynard, *Primes in AP to large moduli II*, Thms. 1.1 p.2 and 1.2 p.3, arXiv:2006.07088; Pascadi, *On the exponents of distribution of primes and smooth numbers*, Thm. 1.3 p.2, arXiv:2505.00653v2 | Triply well-factorable / upper-linear-sieve prime AP up to `3/5`, `7/12`, and `5/8`/`3/5` respectively | Fixed residue in the stated theorems; coefficient class does not contain the signed pivotal threshold; prime AP is unweighted by `mu((N-p)/q)`. Extra modulus exponent is irrelevant to the `e=1` subpower multiplier. |

Maynard's *Uniform residue classes* paper (arXiv:2006.08250, Thms. 1.1–1.3, printed pp.3–4) confirms that growing-residue uniformity can be achieved for specially factorized plain prime-AP families. That does not address the Möbius quotient either.

## 3. Exponent and outer-family ledger

Write `L=log N`. Since

\[
R=\exp((\log\log(3N))^3),
\]

the raw number of candidate `(s,ell)` pairs is at most

\[
R\pi(R)=R^{2+o(1)}
=\exp((2+o(1))(\log\log N)^3).
\]

This is `N^{o(1)}` but it is **larger than every fixed power of `log N`**. Therefore it is illegal to apply an `L^{-A}` estimate to each `(s,ell)` separately and then pay the raw family count. A useful theorem must preserve a harmonic/factorable aggregate or stronger cancellation across the pivotal family.

The natural harmonic cost is much smaller. For `e=1`,

\[
\sum_{\ell\le R}\frac{\log\ell}{\ell}
\sum_{R/\ell<s\le R}\frac1s
\ll(\log R)^2
\asymp(\log\log N)^6.
\tag{296.3}
\]

For `e>=2`,

\[
\sum_{\ell\le R}(\log\ell)
\sum_{e\ge2}\ell^{-e}
\sum_{R/\ell<s\le R}s^{-1}
\ll1.
\tag{296.4}
\]

Thus a future theorem with natural `1/(s ell^e)` density and **aggregate** uniformity would have an affordable outer-family ledger.

But the prime-power layer cannot be deleted merely from (296.4). At its natural scale an `O(N)` contribution is still possible, while Route123 needs `o(N)`. Also, although `e=1` has numerical multiplier `s ell<=R^2=N^{o(1)}`, for `e>=2` the multiplier `s ell^e` can be a fixed power of `N` despite its radical being subpower. All prime-power layers must therefore remain explicit.

A useful coefficient bound following from (296.1) is

\[
\boxed{|D_R(y)|\le2\log R.}
\tag{296.5}
\]

## 4. Primitive residue and fixed-target audit

Rewriting a term of (296.2) as a prime progression gives

\[
p=N-qv\quad\Rightarrow\quad p\equiv N\pmod q,
\qquad q=s\ell^e.
\]

The audited prime-AP/dispersion theorems generally require `(N,q)=1` (or `(a,dq)=1`). The pivotal threshold does not impose this. The nonprimitive gcd layers `(N,s ell^e)>1` therefore cannot be silently discarded. On actual prime support they are arithmetically restricted because the gcd divides `p`, but `Lambda` also has prime-power support; a complete endpoint/prime-power aggregation would be needed before claiming them negligible. I do not make that claim here.

The fixed-target quantifier is a separate issue. Theorems whose constants are `O_a(...)` for a fixed integer `a` cannot be invoked with `a=N`. Lichtman's 2023 Theorem 1.7 is notable because it does provide large-`a` uniformity, but only for the plain, primitive, triply-well-factorable prime-AP problem.

## 5. Route126 localization guardrail

This child does not use ordinary `q`/`b` localization, Cauchy-first, or BDH-first arguments.

The boundary coefficient (296.1) is formed **after the exact signed selector derivative is recombined**; Route123's cancellation removes the retained-fiber `q=1` contribution before the pivotal representation is written. This is why H4 is a legitimate special aggregate to test.

However, any theorem stable under ordinary localization of the upstream Route118 `q` family still exposes the `q=1` atom, and ordinary slope localization exposes `b=2`, exactly as Route126 warns. Likewise, estimating each `s ell^e` cell separately destroys the signed pivotal aggregate and faces the raw `R^{2+o(1)}` family loss. A genuinely new theorem must therefore be nonlocal in precisely the useful sense: it must average the one fixed threshold-crossing signed family before taking a positive norm.

## 6. Minimal missing theorem suggested by the scan

A theorem that would genuinely advance H4 could be substantially weaker than pointwise fixed-`q` Chowla, but it needs an interface schematically like

\[
\sum_{\ell\le R}(\log\ell)
\sum_{e\ge1}
\sum_{\substack{s\le R,\ \mu^2(s)=1\\(s,\ell)=1,\ s\ell>R}}
\mu(s)
\sum_{\substack{v<N/(s\ell^e)\\P^-(v)>R}}
\mu(v)\Lambda(N-s\ell^e v)
=o(N)
\]

uniformly for every fixed even `N`, with the pivotal family retained as one signed aggregate. Equivalent formulations may split gcd and prime-power layers, but must restore all of them in the final ledger.

Among the audited literature, no theorem supplies this. In particular, the missing ingredient is **not** simply a better exponent of distribution for primes: for the principal `e=1` boundary the modulus is already `N^{o(1)}`. What is missing is a fixed-fiber dispersion/correlation theorem that accepts a multiplier-created averaging family together with the Möbius quotient.

**Goldbach remains OPEN.**
