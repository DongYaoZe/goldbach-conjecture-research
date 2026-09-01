# G750 RESULT — strict-blind global gcd-incidence replay

Status: **OPEN / exact reduction obtained; no Goldbach proof.**

This RESULT was derived under the G750 strict-blind rule. Before freezing it I did **not** read `outputs/G745` or Route378/379/380.

## 1. Fixed-target starting point

Fix one adversarial even integer `N >= 4` and put `L=N-1`. Work with the weighted binary convolution

\[
R_\Lambda(N)=\sum_{1\le n\le N-1}\Lambda(n)\Lambda(N-n).
\]

For every positive integer `m`,

\[
\Lambda(m)=-\sum_{d\mid m}\mu(d)\log d.
\]

Hence, before any positivity or norm,

\[
R_\Lambda(N)
 =\sum_{d,e\le L}\mu(d)\mu(e)\log d\log e\;C_N(d,e),
\]

where

\[
C_N(d,e)=\#\{1\le n\le L:d\mid n,\ e\mid N-n\}.
\]

All physical Möbius signs are retained in this identity.

## 2. Exact gcd descent

Let `g=(d,e)`. The two congruences are compatible iff `g|N`. If `mu(d)mu(e) != 0`, then `d,e` are squarefree. Write

\[
d=ga,\qquad e=gb,
\]

so that

\[
(a,b)=1,\qquad (ab,g)=1,\qquad \mu(d)\mu(e)=\mu^2(g)\mu(a)\mu(b)=\mu(a)\mu(b).
\]

Put `M=N/g`. Because every admissible `n` is divisible by `g`, writing `n=gm` gives the exact one-count

\[
C_N(ga,gb)=C_M(a,b)
=\#\{1\le m\le M-1:m\equiv0\pmod a,\ m\equiv M\pmod b\}.
\]

Since `(a,b)=1`, there is one residue class `rho=rho(M;a,b)` modulo `q=ab` satisfying

\[
\rho\equiv0\pmod a,\qquad \rho\equiv M\pmod b.
\]

No averaging in `N` has been used.

## 3. Exact finite Fourier completion

Let `e_q(x)=exp(2 pi i x/q)` and

\[
D_K(h;q)=\sum_{m=1}^{K} e_q(hm).
\]

For `q=ab`, the exact completion of the interval `1 <= m <= M-1` is

\[
C_M(a,b)=\frac{M-1}{q}+E_M(a,b),
\]

with

\[
E_M(a,b)
=\frac1q\sum_{h=1}^{q-1}e_q(-h\rho)D_{M-1}(h;q).
\]

For `q=1` the nonzero-frequency sum is empty and `E_M(1,1)=0`.

Equivalently, because an interval of length `M-1` contains either `floor((M-1)/q)` or `ceil((M-1)/q)` representatives of any fixed residue class,

\[
|E_M(a,b)|<1.
\]

This is an exact finite statement, not an asymptotic estimate.

Therefore

\[
R_\Lambda(N)=Z(N)+F(N),
\]

where

\[
Z(N)=
\sum_{\substack{g\mid N\\ \mu^2(g)=1}}
\ \sum_{\substack{a,b\ge1\\(a,b)=1,(ab,g)=1\\ga\le L,\ gb\le L}}
\mu(a)\mu(b)\log(ga)\log(gb)
\frac{N/g-1}{ab},
\]

and

\[
F(N)=
\sum_{\substack{g\mid N\\ \mu^2(g)=1}}
\ \sum_{\substack{a,b\ge1\\(a,b)=1,(ab,g)=1\\ga\le L,\ gb\le L}}
\mu(a)\mu(b)\log(ga)\log(gb)E_{N/g}(a,b).
\]

`Z` is the continuous / zero-frequency term **in the gcd-descended coordinate** and `F` is the complete finite-frequency correction.

## 4. The zero mode is coordinate-dependent

If completion is performed before dividing out the gcd, the zero mode is instead

\[
Z_{raw}(N)
=(N-1)\sum_{\substack{d,e\le L\\(d,e)\mid N}}
\frac{\mu(d)\mu(e)\log d\log e}{[d,e]}.
\]

For one contributing triple `(g,a,b)`, the raw zero term is

\[
\frac{N-1}{gab},
\]

whereas after gcd descent it is

\[
\frac{N/g-1}{ab}=\frac{N-g}{gab}.
\]

Their difference is exactly

\[
-\frac{g-1}{gab}.
\]

The finite remainder shifts by the opposite amount. Thus the label “zero mode” is **not canonical under this exact change of coordinate**; only `Z+F` is invariant. This prevents one from identifying a purported main term merely because it is the `h=0` contribution in one completion.

## 5. Does the Goldbach singular series emerge exactly?

Define the usual local-density benchmark

\[
\mathfrak S(N)=\prod_p \sigma_p(N),
\qquad
\sigma_p(N)=\frac{1-\nu_p(N)/p}{(1-1/p)^2},
\]

where `nu_p(N)` is the number of residue classes mod `p` excluded by `n == 0 (mod p)` or `N-n == 0 (mod p)`. Hence

\[
\nu_p(N)=\begin{cases}
1,&p\mid N,\\
2,&p\nmid N,
\end{cases}
\]

and for even `N`

\[
\mathfrak S(N)
=2C_2\prod_{\substack{p\mid N\\p>2}}\frac{p-1}{p-2},
\qquad
C_2=\prod_{p>2}\left(1-\frac1{(p-1)^2}\right).
\]

The exact finite zero mode `Z(N)` above does **not** algebraically collapse to `N * mathfrak S(N)` (nor to `(N-1)*mathfrak S(N)`). There are two structural reasons:

1. the conditions `ga <= N-1` and `gb <= N-1` are hard coupled finite cutoffs, so the Möbius box does not factor as an Euler product;
2. the coefficients contain `log(ga)log(gb)`, so even after fixing `g` the finite zero mode is a differentiated/truncated Möbius object rather than the local-density product itself.

A concrete exact diagnostic is `N=4`. The gcd-descended zero mode is

\[
Z(4)=(\log2)^2+\log2\log3,
\]

while

\[
R_\Lambda(4)=(\log2)^2,
\qquad
F(4)=-\log2\log3.
\]

Thus even the complete weighted convolution is not its zero mode, and the standard asymptotic singular-series expression cannot be an exact fixed-`N` identity here.

Conclusion: the singular series can at most arise after a **separate asymptotic analysis of the finite truncated zero-mode sum together with the finite correction**. It is not produced for free by exact gcd incidence and `h=0` completion.

## 6. What estimate on the finite correction is actually sufficient?

For positivity of the von-Mangoldt convolution itself, the exact weakest one-sided condition in this coordinate is simply

\[
F(N)>-Z(N).
\]

An absolute estimate such as `|F(N)|<Z(N)` is stronger than necessary and is only useful when `Z(N)>0` is already proved.

However, `R_Lambda(N)>0` alone does **not** yet prove binary Goldbach because `Lambda` also weights proper prime powers. Define

\[
B(N)=\sum_{\substack{1\le n\le N-1\\
\text{at least one of }n,N-n\text{ is a proper prime power}}}
\Lambda(n)\Lambda(N-n).
\]

Then the genuine prime-prime weighted count is exactly

\[
P(N)=\sum_{p+q=N}\log p\log q
=Z(N)+F(N)-B(N).
\]

Therefore the exact weakest one-sided threshold which forces a prime representation is

\[
\boxed{F(N)>B(N)-Z(N).}
\]

This is the correct fixed-target sufficient criterion for Goldbach in this coordinate.

The contamination is elementary and sublinear. If `Q(N)` is the number of proper prime powers at most `N`, then

\[
Q(N)\le \sqrt N+N^{1/3}\log_2 N,
\]

so

\[
0\le B(N)
\le 2\bigl(\sqrt N+N^{1/3}\log_2 N\bigr)(\log N)^2
=o(N).
\]

Thus any eventual lower bound `Z(N)+F(N) >= cN` with fixed `c>0` would beat prime-power contamination for all sufficiently large `N`, with the remaining finite range to be checked separately.

If one later proves

\[
Z(N)=N\mathfrak S(N)+\Delta_0(N),
\]

then the exact Goldbach threshold becomes

\[
\Delta_0(N)+F(N)>B(N)-N\mathfrak S(N).
\]

Again, a two-sided `o(N)` or relative-power-saving estimate is convenient but substantially stronger than the weakest required one-sided inequality.

## 7. Why the trivial finite-frequency bound is useless

The exact one-count discrepancy gives `|E_M(a,b)|<1`, hence triangle inequality yields only

\[
|F(N)|
\le
\sum_{g\mid N}\ \sum_{a,b\ll N/g}
|\mu(a)\mu(b)|\log(ga)\log(gb),
\]

which is at best of order `N^2 log^2 N` by a crude estimate. The expected main scale is only order `N`.

Therefore the route has not reduced Goldbach to a local per-residue discrepancy estimate. The remaining obstacle is a genuinely global **signed cancellation problem across `(g,a,b,h)`**, retaining the Möbius signs and CRT phases before positivity.

## 8. Certification / no-go boundary

**Proved internally from exact finite identities:**
- double Möbius expansion of the fixed-`N` weighted convolution;
- gcd compatibility criterion and exact gcd descent;
- one-residue-class structure modulo `ab`;
- exact finite Fourier decomposition `R_Lambda=Z+F`;
- coordinate dependence of the zero-mode split;
- one-sided correction thresholds above;
- elementary `o(N)` proper-prime-power contamination bound.

**Not proved:**
- `Z(N) ~ N mathfrak S(N)` uniformly for every fixed adversarial even target;
- any `O(N^{1-delta})`, `o(N)`, or sufficiently strong one-sided estimate for the global finite correction `F(N)`;
- positivity of the prime-prime count for every even `N`.

The strict-blind replay therefore certifies an exact global gcd-incidence coordinate but **does not close Goldbach**. The finite correction remains the decisive analytic obstruction.
