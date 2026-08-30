# G07 RESULT — rigorous circle-method decomposition and the pointwise minor-arc target

Research date: 2026-08-28

Overall status: **open**. This note does **not** prove the binary Goldbach conjecture. It isolates a fully rigorous major-arc lower bound and an explicit pointwise minor-arc condition which would be sufficient for positivity for every sufficiently large even integer. The latter condition is not supplied by current literature.

## 1. Weighted representation functions

Let
\[
e(x):=e^{2\pi i x},\qquad
S_\Lambda(\alpha;N):=\sum_{n\le N}\Lambda(n)e(\alpha n).
\]
Define the standard von-Mangoldt weighted binary representation function
\[
r_\Lambda(N):=\sum_{n_1+n_2=N}\Lambda(n_1)\Lambda(n_2).
\]

**[proved_lemma] Exact circle identity.** Fourier orthogonality gives
\[
\boxed{
r_\Lambda(N)=\int_0^1 S_\Lambda(\alpha;N)^2e(-N\alpha)\,d\alpha .
}
\]

For literal primes define
\[
S_\theta(\alpha;N):=\sum_{p\le N}(\log p)e(\alpha p),
\qquad
R_\theta(N):=\sum_{p_1+p_2=N}(\log p_1)(\log p_2).
\]
Then also
\[
R_\theta(N)=\int_0^1S_\theta(\alpha;N)^2e(-N\alpha)\,d\alpha,
\]
and `R_theta(N)>0` is exactly equivalent to a Goldbach representation of `N` by two primes.

**[proved_lemma] Prime-power contamination.**
\[
\boxed{0\le r_\Lambda(N)-R_\theta(N)\ll \sqrt N\log N.}
\]
Indeed,
\[
\sum_{p^k\le N,\,k\ge2}\log p
=\sum_{k\ge2}\theta(N^{1/k})\ll\sqrt N,
\]
by the Chebyshev bound `theta(x)=O(x)`; if one coordinate is a proper prime power, the other von-Mangoldt factor is at most `log N`. Thus a positive lower bound of fixed linear size for `r_Lambda(N)` eventually forces `R_theta(N)>0`.

This bookkeeping matters: positivity of a von-Mangoldt convolution must not silently be identified with positivity of the prime-prime convolution.

## 2. A disjoint, audit-friendly major-arc system

Put `L=log N`. Let
\[
B=L^{1/4},
\]
and let
\[
W=\prod_{p\le z}p
\]
be the largest primorial not exceeding `L^{1/4}`. For sufficiently large `N`, `B,W\to\infty` and `2BW^2<N`.

Define, on the circle `R/Z`,
\[
\mathfrak M:=
\bigcup_{q\mid W}\ \bigcup_{(a,q)=1}
\left\{\alpha:\left|\alpha-\frac aq\right|\le\frac BN\right\},
\qquad
\mathfrak m:=[0,1)\setminus\mathfrak M.
\]
Two distinct reduced fractions with denominators at most `W` differ by at least `1/W^2`; hence these arcs are disjoint. Also
\[
\sum_{q\mid W}\varphi(q)=W,
\qquad
\tau(W)\le W.
\]

This is deliberately not the largest possible major-arc set. The advantage is that its principal term factorizes exactly as a finite Euler product and has a transparent uniform positive lower bound.

## 3. Major-arc approximation and tracked error

For `alpha=a/q+beta` in `mathfrak M`, write
\[
V_N(\beta):=\int_0^N e(\beta t)\,dt.
\]

**[literature] Siegel–Walfisz input.** Uniformly for `q<= (log x)^A` and `(b,q)=1`, the prime number theorem in progressions gives
\[
\psi(x;q,b)=\frac{x}{\varphi(q)}+O_A\!\left(xe^{-c_A\sqrt{\log x}}\right).
\]
The classical constants may be ineffective.

**[proved_lemma from the literature input] Arcwise approximation.** Splitting progression sums at `sqrt(N)` and partially summing against `e(beta x)` yields, uniformly for `q|W`, `(a,q)=1`, `|beta|<=B/N`,
\[
S_\Lambda(a/q+\beta;N)
=\frac{\mu(q)}{\varphi(q)}V_N(\beta)+E_{q,a}(\beta),
\]
with
\[
|E_{q,a}(\beta)|\le N\Delta_N,
\]
where a safe loss-tracked choice is
\[
\boxed{
\Delta_N\ll_A
W(1+B)e^{-c'_A\sqrt L}
+\frac{WL}{\sqrt N}
+\frac{WL}{N}.
}
\]
The `WL/sqrt(N)` term covers the low part of the progression sums, and the final term harmlessly covers the non-coprime von-Mangoldt terms, which are prime powers of primes dividing `q`.

For the concrete `B,W<=L^{1/4}`, `Delta_N=o(1)`.

## 4. Exact principal major-arc main term

Set `gamma=N beta`. Since
\[
V_N(\beta)
=N e(\gamma/2)\frac{\sin(\pi\gamma)}{\pi\gamma},
\]
one has the exact phase cancellation
\[
V_N(\beta)^2e(-N\beta)
=N^2\left(\frac{\sin(\pi\gamma)}{\pi\gamma}\right)^2.
\]
Therefore
\[
\int_{-B/N}^{B/N}V_N(\beta)^2e(-N\beta)\,d\beta
=NJ(B),
\]
where
\[
J(B):=\int_{-B}^{B}
\left(\frac{\sin\pi t}{\pi t}\right)^2dt.
\]
Using `int_R sinc^2 = 1` and the elementary tail estimate gives
\[
\boxed{J(B)\ge1-\frac{2}{\pi^2B}.}
\]

Summing `e(-Na/q)` over reduced numerators gives the Ramanujan sum `c_q(N)`. Hence:

**[proved_lemma] Exact value of the principal approximant.**
\[
\boxed{
M_0(N)=NJ(B)\mathfrak S_W(N),
\qquad
\mathfrak S_W(N):=
\sum_{q\mid W}\frac{\mu(q)^2c_q(N)}{\varphi(q)^2}.
}
\]
Because every divisor of `W` is squarefree,
\[
\boxed{
\mathfrak S_W(N)=
\prod_{p\mid W}\left(1+\frac{c_p(N)}{(p-1)^2}\right).
}
\]
For primes `p`,
\[
c_p(N)=
\begin{cases}
p-1,&p\mid N,\\
-1,&p\nmid N.
\end{cases}
\]
Thus for even `N`, the factor at `p=2` is `2`; for odd `p`, the factor is `p/(p-1)` if `p|N` and `1-1/(p-1)^2` otherwise. If
\[
C_2:=\prod_{p>2}\left(1-\frac1{(p-1)^2}\right)
\approx0.6601618158,
\]
then
\[
\boxed{
\mathfrak S_W(N)\ge2C_2\approx1.3203236316
\quad(N\ \mathrm{even}).
}
\]

This lower bound is uniform in the even target `N`. It is a finite-product statement: no convergence or truncation-tail interchange is hidden in it.

Parity stress test: if `N` is odd, the `p=2` factor is zero. The positive lower bound is asserted only for even `N`.

## 5. Difference between the true major integral and its principal term

On one arc,
\[
\left|\frac{\mu(q)}{\varphi(q)}V_N(\beta)\right|
\le\frac N{\varphi(q)}.
\]
Expanding `(A+E)^2-A^2`, integrating over an arc of length `2B/N`, and summing the `phi(q)` reduced numerators gives
\[
\left|r_{\mathfrak M}(N)-M_0(N)\right|
\le N\varepsilon_M(N),
\]
where
\[
\boxed{
\varepsilon_M(N):=
4B\tau(W)\Delta_N+2BW\Delta_N^2.
}
\]
Since `tau(W)<=W` and `B,W<=L^{1/4}`,
\[
\varepsilon_M(N)
\ll_A
Le^{-c'_A\sqrt L}
+\frac{L^{3/2}}{\sqrt N}
+L^{1/2}\Delta_N^2
=o(1).
\]
Therefore:

**[proved_lemma, conditional only on the cited Siegel–Walfisz input] Uniform major-arc lower bound.** For every sufficiently large even `N`,
\[
\boxed{
r_{\mathfrak M}(N)
\ge
N\left[
2C_2\left(1-\frac{2}{\pi^2B}\right)-\varepsilon_M(N)
\right].
}
\]

The threshold implicit in “sufficiently large” is not effective if this is implemented using the classical ineffective Siegel–Walfisz theorem.

## 6. The exact pointwise minor-arc target sufficient for Goldbach

Define the signed minor-arc Fourier coefficient
\[
E_{\mathfrak m}(N):=
\int_{\mathfrak m}S_\Lambda(\alpha;N)^2e(-N\alpha)\,d\alpha.
\]
The decomposition
\[
\boxed{r_\Lambda(N)=r_{\mathfrak M}(N)+E_{\mathfrak m}(N)}
\]
is exact.

Let `C_pp` be a valid absolute constant such that
\[
r_\Lambda(N)-R_\theta(N)\le C_{pp}\sqrt N\log N
\]
for all sufficiently large `N`.

**[proved_lemma] Pointwise positivity criterion.** Every sufficiently large even `N` satisfying
\[
\boxed{
|E_{\mathfrak m}(N)|
<
N\left[
2C_2\left(1-\frac{2}{\pi^2B}\right)-\varepsilon_M(N)
\right]
-C_{pp}\sqrt N\log N
}
\]
has `R_theta(N)>0`, hence is a sum of two primes.

Consequently, either of the following is more than sufficient:
\[
\boxed{E_{\mathfrak m}(N)=o(N)
\quad\text{pointwise for every sufficiently large even }N,}
\]
or, for example, the fixed-margin estimate
\[
\boxed{|E_{\mathfrak m}(N)|\le C_2N}
\]
for every sufficiently large even `N`.

**[open] This pointwise signed-coefficient estimate is the unresolved blocker.** It is not obtained below, and the current primary literature checked for this task does not provide it.

## 7. Conventional full-singular-series formulation

The preceding custom arcs were chosen for auditability. The standard literature uses a larger major-arc system and writes the Hardy–Littlewood singular series
\[
\mathfrak S(N)=
\begin{cases}
0,&N\ \text{odd},\\[3pt]
2C_2\displaystyle\prod_{\substack{p\mid N\\p>2}}\frac{p-1}{p-2},&N\ \text{even}.
\end{cases}
\]
Thus `mathfrak S(N)>=2C_2` for even `N`.

**[literature]** Bhowmik–Grimmelt, in the proof of their Theorem 4.3, give for polylogarithmic major arcs the pointwise decomposition
\[
\boxed{
r_2(N)=N\mathfrak S(N)
+O\!\left(Ne^{-c\sqrt{\log N}}\right)
+r_{\mathfrak m}(N).
}
\]
The major-arc error is therefore pointwise negligible. After subtracting proper-prime-power contamination, a sufficient conventional target is
\[
|r_{\mathfrak m}(N)|
< N\mathfrak S(N)
-C_MNe^{-c\sqrt{\log N}}
-C_{pp}\sqrt N\log N.
\]
Again `r_m(N)=o(N)` pointwise for every sufficiently large even `N` would suffice.

This agrees with the custom decomposition but exposes the full singular series rather than its finite uniformly positive subproduct.

## 8. Why a naive frequency-pointwise bound cannot solve the blocker

A tempting but destructive use of absolute values is
\[
|E_{\mathfrak m}(N)|
\le\int_{\mathfrak m}|S_\Lambda(\alpha;N)|^2d\alpha.
\]
One might then try to force `sup_m |S_Lambda|=O(sqrt(N))`.

**[refuted] Such an `O(sqrt(N))` bound is impossible on the thin minor set above.** Parseval and the prime number theorem give
\[
\int_0^1|S_\Lambda(\alpha;N)|^2d\alpha
=\sum_{n\le N}\Lambda(n)^2
\sim N\log N.
\]
The major-set measure is
\[
|\mathfrak M|=\frac{2B}{N}\sum_{q\mid W}\varphi(q)
=\frac{2BW}{N}.
\]
With the trivial `sup |S_Lambda|=O(N)`,
\[
\int_{\mathfrak M}|S_\Lambda|^2\ll BWN
\ll N(\log N)^{1/2}=o(N\log N).
\]
Hence
\[
\int_{\mathfrak m}|S_\Lambda|^2\sim N\log N,
\]
and therefore
\[
\sup_{\mathfrak m}|S_\Lambda|\gg\sqrt{N\log N}.
\]
The binary problem thus genuinely requires cancellation in the **specific signed Fourier coefficient**
`int_m S(alpha)^2 e(-N alpha)dalpha`; absolute-value control discards the needed oscillation.

## 9. Hidden-averaging audit against current literature

**[literature]** Gautami Bhowmik and Lasse Grimmelt, *The exceptional set of the Goldbach problem*, arXiv:2607.27282v2 (submitted 2026-07-29, revised 2026-08-13; to appear in *Analysis Mathematica*) provide a particularly current diagnostic.

- Proposition 4.1 (Vinogradov–Vaughan) gives, when `|alpha-a/q|<q^-2`,
  \[
  S(\alpha)\ll
  \left(Nq^{-1/2}+N^{4/5}+(Nq)^{1/2}\right)(\log N)^4.
  \]
- Lemma 4.2 controls the **second moment over target integers** of the minor-arc coefficients.
- Theorem 4.3 (Chudakov; van der Corput; Estermann) combines the pointwise major term with that second moment and Chebyshev's inequality to obtain an almost-all result.
- Theorem 5.1 restates the Montgomery–Vaughan power-saving exceptional-set theorem.
- Section 7 constructs a smooth major-arc weight. Lemma 7.3 / equation (7.9) is again a second-moment approximation in `N`; Lemma 7.4 is the smoothed explicit formula used to expand the major contribution.

**[open]** None of these mean-square statements permits fixing an arbitrary even `N` and concluding `r_m(N)=o(N)`. Promoting an `L^2` estimate over `N` to a uniform pointwise estimate would be a hidden averaging error.

**[literature]** János Pintz, *A new explicit formula in the additive theory of primes with applications II. The exceptional set in Goldbach's problem*, arXiv:1804.09084v2 (2018-04-30), proves `E(X)<X^0.72` for sufficiently large `X`. This is a major improvement in the exceptional set, but it still allows exceptional even integers and therefore does not imply the pointwise target required here.

## 10. Optional smoothing

If one instead takes a smooth weight `w in C_c^infty(0,1)` and
\[
S_w(\alpha)=\sum_n\Lambda(n)w(n/N)e(\alpha n),
\]
the same rational major-arc coefficient `mu(q)/phi(q)` appears. The sharp archimedean factor `J(B)` is replaced by a smooth convolution integral. For a symmetric nonnegative `w`, the full-line limiting factor is
\[
\int_0^1 w(t)w(1-t)\,dt>0.
\]
This can improve analytic tails and is the philosophy behind the smooth explicit formulas in Helfgott and in Bhowmik–Grimmelt Section 7. It does **not** remove the binary pointwise minor-arc obstruction, so the sharp cutoff was retained above to keep constants and positivity transparent.

## 11. Stress tests

- **[proved_lemma] Parity:** the local `p=2` factor is `2` for even targets and `0` for odd targets; no odd-target statement is smuggled into the proof.
- **[open] Hidden averaging:** current minor-arc estimates checked here become representation theorems only after averaging over `N`; this is exactly the forbidden upgrade for an every-`N` proof.
- **[proved_lemma] Major-arc uniformity:** the custom derivation stays at `q<=W<=L^(1/4)`, inside Siegel–Walfisz; all explicit polylogarithmic losses are shown in `Delta_N` and `epsilon_M`.
- **[open] Effectivity:** the classical Siegel–Walfisz input may make the starting threshold ineffective. An eventual proof would need effective major-arc estimates or an independent way to bridge the finite interval.
- **[proved_lemma] Sign:** the major principal integral is real and positive because its phase cancels to `sinc^2`; the minor term can have either sign and is bounded in absolute value in the sufficient criterion.
- **[proved_lemma] Convergence:** the custom singular factor is finite. No infinite series is interchanged with an `N`-limit in deriving its lower bound.
- **[proved_lemma] Prime powers:** `Lambda`-weighted positivity is transferred to actual primes only after the `O(sqrt(N)log N)` subtraction.
- **[open] Finite exceptions:** even a new theorem proving the pointwise target for all `N>=N0` would still require verification below `N0`. If `N0` were ineffective this cannot be closed merely by citing a finite computation.

## 12. Unresolved blockers and claim status

1. **[open — principal blocker]** Prove, for every sufficiently large even `N`,
   \[
   E_{\mathfrak m}(N)=o(N)
   \]
   (or any explicit fixed-margin bound below the major lower bound). No valid derivation of this statement was found.
2. **[refuted]** Replacing the signed Fourier coefficient by an absolute-value integral and seeking `sup_m |S|=O(sqrt N)` cannot work for the chosen thin arcs; Parseval forces at least `sqrt(N log N)` scale somewhere on the complement.
3. **[open]** Effectivize the eventual threshold if one wants an actual all-integers theorem rather than an ineffective “all sufficiently large” theorem.
4. **[literature]** Oliveira e Silva, Herzog and Pardi report a verification of the even Goldbach conjecture through `4*10^18`; this finite literature result does not automatically bridge an unknown ineffective threshold.
5. **[candidate_breakthrough: none]** The primorial/common-width finite-product device is a useful `proved_lemma` for clean bookkeeping, not a claimed breakthrough: it does not solve the pointwise minor-arc cancellation.

## 13. Primary literature consulted

1. Gautami Bhowmik; Lasse Grimmelt, **“The exceptional set of the Goldbach problem.”** arXiv:2607.27282v2, submitted 2026-07-29, revised 2026-08-13, to appear in *Analysis Mathematica*. URL: https://arxiv.org/abs/2607.27282 . arXiv DOI: 10.48550/arXiv.2607.27282. Relevant: Proposition 4.1, Lemma 4.2, Theorems 4.3 and 5.1, Section 7 (especially Lemmas 7.2–7.4 and equation (7.9)).
2. H. A. Helfgott, **“Minor arcs for Goldbach's problem.”** arXiv:1205.5252, submitted 2012-05-23. URL: https://arxiv.org/abs/1205.5252 . arXiv DOI: 10.48550/arXiv.1205.5252. Relevant: Main Theorem, equations (1.2)–(1.4), explicit smoothed minor-arc exponential-sum bounds for the ternary Goldbach program.
3. H. A. Helfgott, **“Major arcs for Goldbach's problem.”** arXiv:1305.2897, v4 revised 2014-04-14. URL: https://arxiv.org/abs/1305.2897 . arXiv DOI: 10.48550/arXiv.1305.2897. Relevant: Theorems 1.1, 1.2 and 1.4, explicit smoothed major-arc estimates.
4. János Pintz, **“A new explicit formula in the additive theory of primes with applications I. The explicit formula for the Goldbach and Generalized Twin Prime Problems.”** arXiv:1804.05561, submitted 2018-04-16; journal version *Acta Arithmetica* 210 (2023), 53–94. URL: https://arxiv.org/abs/1804.05561 . Journal DOI: 10.4064/aa220728-31-3. Relevant: Theorem 1 / explicit major-arc formula.
5. János Pintz, **“A new explicit formula in the additive theory of primes with applications II. The exceptional set in Goldbach's problem.”** arXiv:1804.09084v2, revised 2018-04-30. URL: https://arxiv.org/abs/1804.09084 . arXiv DOI: 10.48550/arXiv.1804.09084. Abstract states `E(X)<X^0.72` for sufficiently large `X`.
6. H. L. Montgomery; R. C. Vaughan, **“The exceptional set of Goldbach's problem.”** *Acta Arithmetica* 27 (1975), 353–370. DOI: 10.4064/aa-27-1-353-370. Official page: https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/27/0/100637/the-exceptional-set-of-goldbach-s-problem . Restated in Bhowmik–Grimmelt as Theorem 5.1.
7. R. C. Vaughan, **“On Goldbach's problem.”** *Acta Arithmetica* 22 (1972), 21–48. DOI: 10.4064/aa-22-1-21-48. Official volume page: https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/22 .
8. Tomás Oliveira e Silva; Siegfried Herzog; Silvio Pardi, **“Empirical verification of the even Goldbach conjecture and computation of prime gaps up to 4·10^18.”** *Mathematics of Computation* 83 (2014), 2033–2060; electronically published 2013-11-18. DOI: 10.1090/S0025-5718-2013-02787-1. The verified range is finite evidence only.

## Bottom line

**[proved_lemma]** The weighted binary Goldbach coefficient admits a completely explicit circle decomposition whose principal major-arc part is
\[
NJ(B)\mathfrak S_W(N),
\]
with `mathfrak S_W(N)>=2C_2` for every even `N`, and whose major approximation losses tend to zero with the displayed `Delta_N, epsilon_M`.

**[conditional]** A pointwise bound `E_m(N)=o(N)` for every sufficiently large even `N` would imply Goldbach for every sufficiently large even `N`; combined with an effective threshold and verified finite range it would imply the full conjecture.

**[open]** Current literature supplies strong minor-arc estimates only in forms that, for the binary problem, leave an exceptional set. The required every-`N` signed Fourier-coefficient cancellation remains unproved. Therefore G07 produces a rigorous target and obstruction analysis, **not a proof of Goldbach**.
