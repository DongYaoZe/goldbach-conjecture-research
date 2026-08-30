# G11 TRACE — Vaughan / Heath-Brown decomposition for fixed-N Goldbach

All timestamps are local research-session order on 2026-08-28. Claim labels follow `00_RESEARCH_PROTOCOL.md`.

## T00 — session/bootstrap

- Started new durable Local Shell session `s_8085616b2936bdeeb7579b1f`, active run `r_4882f83d2021d94046c7aa64`, label `goldbach-g11-260828`.
- Started Goal plan `e3736a496f5e43878ca0d393b030cd7a` with setup/decomposition/literature/stress-test/final-write steps.
- Bound it to LWS child `goldbach-g11-260828` by the required `python -m lws child-bind-session ...` command; binding command exited 0.
- Read only `00_RESEARCH_PROTOCOL.md`, `tasks/G11.md`, and the directly relevant shared synthesis note `synthesis/PARENT_ROUTE_001_parity_fourier.md`.
- Constraint decision: write only inside `outputs/G11/`; do not touch shared audit/synthesis/task files; do not run Lean/lake; use modest experiments only.

## T01 — problem normalization and first route decision

[proved_lemma] Work with the weighted binary Goldbach representation
\[
r_2(N):=\sum_{n=1}^{N-1}\Lambda(n)\Lambda(N-n),\qquad N\ge 4\text{ even}.
\]
Prime-power terms are lower-order for asymptotic Goldbach work, but they cannot simply be discarded in a pointwise proof without an explicit bound; this will be stress-tested separately.

Research decision: first apply a single Vaughan identity to the `n`-factor and leave `\Lambda(N-n)` intact. This converts the problem into divisor-constrained shifted sums. Then inspect what happens if one decomposes the second Lambda as well. The key question is not whether standard Type I/II estimates exist in an averaged/exponential-sum setting, but whether their hypotheses and savings survive at one fixed additive shift `N` strongly enough to force positivity.

The shared parent note already identifies the relevant standard-of-proof: fixed-`N` pointwise control, with hidden averaging/parity/uniformity/sign/finite-exception issues explicitly audited. No Goldbach claim is being made.

## T02 — exact Vaughan identity selected and finite sign/range check

[literature] I use the standard four-piece form of Vaughan's identity (equivalent to R. C. Vaughan's 1977 identity). For parameters `U,V>1`, write
\[
\Lambda(n)=a_1(n)+a_2(n)+a_3(n)+a_4(n),
\]
with
\[
a_1(n)=\Lambda(n)1_{n\le U},
\]
\[
a_2(n)=-\!\sum_{mdr=n\atop m\le U,\ d\le V}\Lambda(m)\mu(d),
\]
\[
a_3(n)=\sum_{hd=n\atop d\le V}\mu(d)\log h,
\]
\[
a_4(n)=-\!\sum_{mk=n\atop m>U,\ k>1}\Lambda(m)c_V(k),\qquad c_V(k):=\sum_{d\mid k,\ d\le V}\mu(d).
\]
Since `c_V(k)=0` for `1<k\le V`, the last piece is effectively bilinear with `m>U` and `k>V`. A convenient reference spelling out the corresponding Type-I/Type-II split is the Encyclopedia of Mathematics entry “Vaughan identity”; Vaughan's original reference is R. C. Vaughan, “Sommes trigonométriques sur les nombres premiers”, C. R. Acad. Sci. Paris Sér. A-B 285 (1977), no. 16, A981–A983, MR 498434. The commonly quoted consequence is the pointwise minor-arc exponential-sum estimate
\[
S(\alpha)=\sum_{n\le X}\Lambda(n)e(\alpha n)
\ll (Xq^{-1/2}+X^{4/5}+X^{1/2}q^{1/2})(\log X)^4
\]
when `|alpha-a/q|\le q^{-2}` and `(a,q)=1`.

[finite_verified] Before using the identity, I implemented the four pieces locally and checked exact equality `a1+a2+a3+a4=Lambda` for every `1\le n\le500` for parameter pairs `(U,V)=(2,2),(3,3),(4,5),(5,4),(7,6)`. All checks passed. This is only a bookkeeping test, not evidence for Goldbach.

## T03 — single-Vaughan decomposition of r2(N)

[proved_lemma] Substituting `f(n)=Lambda(N-n)` into the four-piece identity gives the exact finite decomposition
\[
r_2(N)=R_1+R_2+R_3+R_4,
\]
where
\[
R_1=\sum_{n\le U}\Lambda(n)\Lambda(N-n),
\]
\[
R_2=-\sum_{m\le U}\Lambda(m)\sum_{d\le V}\mu(d)
\sum_{1\le r<(N)/(md)}\Lambda(N-mdr),
\]
\[
R_3=\sum_{d\le V}\mu(d)\sum_{1\le h<N/d}(\log h)\Lambda(N-dh),
\]
\[
R_4=-\sum_{m>U}\Lambda(m)\sum_{k>V\atop mk<N}c_V(k)\Lambda(N-mk).
\]
Endpoint conventions can be adjusted harmlessly because `n` runs from `1` to `N-1`; the displayed strict inequalities simply enforce `N-n\ge1`.

Classification: `R1` is a short/boundary term; `R2` and `R3` are Type I after grouping `q=md` in `R2`; `R4` is the genuinely Type II shifted-prime bilinear form. In `R2` the grouped coefficient is
\[
A(q)=\sum_{md=q\atop m\le U,d\le V}\Lambda(m)\mu(d),
\]
so the inner object is `sum_r Lambda(N-qr)`, i.e. primes in the single residue class `N (mod q)`. In `R3` the same arithmetic-progression structure occurs with a slowly varying `log h` weight.

[proved_lemma] The local obstruction is visible immediately: if `(q,N)=1`, prime-number-theorem heuristics/major-arc theory predicts
\[
\sum_{r<N/q}\Lambda(N-qr)\sim N/\varphi(q),
\]
whereas for `(q,N)>1` the residue class is non-reduced and its contribution is exceptional/prime-power sized rather than having that main term. Thus the singular-series dependence on the prime factors of `N` is already encoded in the Type-I pieces; it is not legitimate to replace every inner sum by `N/phi(q)` uniformly without the coprimality split.

## T04 — Type-I range: what averaging is actually available

[literature] The Bombieri–Vinogradov theorem gives, for each fixed `A>0` and suitable `B=B(A)`, a bound of the shape
\[
\sum_{q\le X^{1/2}(\log X)^{-B}}\max_{(a,q)=1}\left|\psi(X;q,a)-\frac{X}{\varphi(q)}\right|
\ll_A \frac{X}{(\log X)^A}.
\]
Primary historical anchors: E. Bombieri, “On the large sieve”, Mathematika 12 (1965), 201–225; A. I. Vinogradov, “The density hypothesis for Dirichlet L-series”, Izv. Akad. Nauk SSSR Ser. Mat. 29 (1965), 903–934; and Vaughan's elementary identity-based treatment, R. C. Vaughan, “An elementary method in prime number theory”, Acta Arith. 37 (1980), 111–115. Vaughan's own publication list confirms the latter metadata.

[proved_lemma] This type of averaging is compatible with a fixed target `N`: the residue chosen at modulus `q` is simply `a=N mod q`, and the `max_a` in Bombieri–Vinogradov dominates that choice. Thus there is no hidden average over Goldbach targets here. The average is over the divisor/modulus parameter generated by Vaughan's identity.

[heuristic / literature-dependent implementation] Consequently, if parameters are chosen so that `UV <= N^{1/2}(log N)^{-B}`, e.g. roughly `U=V=N^{1/4}` with logarithmic slack, `R2` and `R3` lie in the classical distribution range after dyadic decomposition/partial summation. Divisor/logarithmic coefficients require the usual weighted variants or Cauchy/Barban–Davenport–Halberstam bookkeeping, but no conceptual pointwise-in-`N` barrier appears at Type I. The main terms must still be combined carefully across `(q,N)=1` and non-coprime moduli to reconstruct the singular series.

Decision: do **not** spend the task trying to optimize Type-I constants or push the level beyond `1/2`; the objective asks whether all pieces can be controlled, and the first genuinely new obstruction is already present in Type II.

## T05 — Type-II form and the first failed shortcut

With `c_V(k)=sum_{d|k,d<=V} mu(d)`, the hard term is
\[
R_4=-\sum_{m>U}\Lambda(m)\sum_{k>V,\,mk<N}c_V(k)\Lambda(N-mk).
\]
Dyadically this is a finite sum of blocks
\[
T_{M,K}(N)=\sum_{m\sim M}\alpha_m\sum_{k\sim K}\beta_k\Lambda(N-mk),
\qquad MK\lesssim N,
\]
with `alpha_m` essentially `Lambda(m)` and `beta_k=c_V(k)` (divisor-bounded). For `U,V` near `N^{1/4}`, the difficult blocks include genuinely balanced ranges with both variables power-sized.

[refuted] Tempting shortcut: “Vaughan Type II sums have a power-saving bilinear estimate, so `R4=o(N)` pointwise.” This is not a valid invocation of the standard Type-II theory. Classical Vaughan estimates apply when the test function is an additive character `e(alpha mk)` (or another sequence with a proved bilinear estimate). Here the test function is the *shifted prime weight* `Lambda(N-mk)`. Proving cancellation of `c_V(k)` against that weight uniformly for every fixed `N` is a different bilinear prime-correlation problem.

[proved_lemma] A direct Cauchy–Schwarz in `m` exposes why generic norm bounds stall:
\[
|T_{M,K}(N)|^2
\le \Bigl(\sum_{m\sim M}|\alpha_m|^2\Bigr)
\sum_{m\sim M}\left|\sum_{k\sim K}\beta_k\Lambda(N-mk)\right|^2.
\]
Expanding the second factor produces off-diagonal correlations
\[
\sum_{k_1,k_2}\beta_{k_1}\overline{\beta_{k_2}}
\sum_{m\sim M}\Lambda(N-mk_1)\Lambda(N-mk_2).
\]
For `k1 != k2`, the inner sum asks for simultaneous primality of two linear forms in `m`. Upper-bound sieve can control its magnitude, but after absolute values it does not create the signed cancellation in the `beta_k` weights needed to force a power saving. This is the same structural reason that “bilinear” by itself does not mean “solved”.

## T06 — finite experiment specifically falsifying “Type II is obviously tiny”

[finite_verified] I computed the exact four Vaughan contributions for a few modest fixed even `N`, with `U=V=floor(N^{1/4})`, constructing `a4` from the exact identity. Results (weighted `Lambda*Lambda` normalization):

- `N=10000`, `U=V=10`: `r2=16855.214`, `R4=-14267.051`, so `R4/N=-1.4267`.
- `N=20000`, `U=V=11`: `r2=36539.865`, `R4=-18827.942`, so `R4/N=-0.9414`.
- `N=50000`, `U=V=14`: `r2=86993.424`, `R4=-35981.024`, so `R4/N=-0.7196`.
- `N=100000`, `U=V=17`: `r2=176573.650`, `R4=-36929.745`, so `R4/N=-0.3693`.

The four pieces recombined to `r2` to floating error below `1e-9`. This finite experiment proves nothing asymptotic, but it decisively rejects any bookkeeping assumption that the Type-II piece is automatically a negligible boundary remainder at natural parameters. Considerable cancellation with the Type-I pieces occurs.

## T07 — circle-method restatement of the same bottleneck

Define `S(alpha)=sum_{n<N} Lambda(n)e(alpha n)`. Exactly,
\[
r_2(N)=\int_0^1 S(\alpha)^2e(-N\alpha)\,d\alpha.
\]
[literature] Bhowmik–Grimmelt, “The exceptional set of the Goldbach problem”, arXiv:2607.27282 (v1 dated 2026-07-29; current arXiv page consulted 2026-08-28), Proposition 3 records the Vinogradov–Vaughan bound
\[
S(\alpha)\ll (Nq^{-1/2}+N^{4/5}+(Nq)^{1/2})(\log N)^4
\]
for `|alpha-a/q|<q^{-2}`. Their Lemma 1 then uses this via an `L^infty x L^2` argument to obtain a **mean square over target integers N**, and Theorem 4 recovers the classical “almost all even integers” result. Their Theorem 5 states the Montgomery–Vaughan power-saving exceptional-set theorem. Exact historical source for the latter: H. L. Montgomery and R. C. Vaughan, “The exceptional set in Goldbach's problem”, Acta Arith. 27 (1975), 353–370, DOI `10.4064/AA-27-1-353-370`.

[proved_lemma] Why the pointwise exponential-sum estimate that is powerful for ternary Goldbach is insufficient for binary Goldbach under absolute values: Parseval gives
\[
\int_0^1|S(\alpha)|^2d\alpha=\sum_{n<N}\Lambda(n)^2\asymp N\log N.
\]
For the binary minor-arc coefficient, dropping the phase `e(-N alpha)` yields an upper bound of this order, which is larger than the desired main scale `asymp N`. In the ternary problem one has an extra factor and can combine a minor-arc supremum saving with this `L^2` mass to beat the `N^2` main term; in the binary problem that extra factor is absent. Hence the missing estimate must exploit the oscillation tied to the *specific Fourier coefficient N* (or an equivalent fixed-shift bilinear structure), not merely a norm bound for `S`.

This exactly matches the direct Type-II obstruction in T05: after Vaughan decomposition, the needed information is a fixed-`N` bilinear/spectral correlation, whereas the standard pointwise-in-`alpha` Type-II estimate plus Parseval naturally yields exceptional-set control when one averages over `N`.

## T08 — applying Vaughan to both Lambda factors

[proved_lemma] Apply the *same exact* four-piece Vaughan decomposition separately to `Lambda(n)` and `Lambda(N-n)`. Then
\[
r_2(N)=\sum_{i=1}^4\sum_{j=1}^4 R_{ij}(N),\qquad
R_{ij}(N):=\sum_{n=1}^{N-1}a_i(n)a_j(N-n).
\]
This is a 16-term finite identity; symmetry gives `R_ij=R_ji` if the same `U,V` are used, but retaining all 16 terms makes the geometry transparent.

After expanding divisibility variables, the non-boundary classes have the following schematic forms.

- Type-I/Type-I: sums over solutions of `q r + q' s=N`, with at least the divisor coefficients `q,q'` arising from the short Vaughan variables.
- Type-I/Type-II: sums over `q r + m k=N`, with `q` short but `m,k` both nontrivial.
- Type-II/Type-II:
\[
\sum_{mk+m'k'=N}\Lambda(m)c_V(k)\Lambda(m')c_V(k')
\]
(up to the two minus signs, which multiply to plus), subject to the Vaughan range cutoffs.

[open] The double decomposition has *not* produced an independent small parameter. In the II/II block it replaces one shifted-prime bilinear correlation by a four-variable additive equation between two products. Any estimate strong enough to evaluate this pointwise for every fixed `N` must still exploit substantial cancellation in the Möbius-derived `c_V` coefficients or some new spectral/additive structure. Merely counting solutions of `mk+m'k'=N` by divisor bounds gives at best a size bound on the wrong scale and discards the signs.

[refuted] Therefore the second tempting shortcut — “decompose both Lambdas until all remaining factors are elementary divisor-bounded sequences, then apply generic bilinear estimates” — is invalid. The primality detector has not disappeared; its difficulty has moved into the signed convolution coefficients and the additive constraint joining the two factorizations.

Fourier check: if `A_i(alpha)=sum_{n<N}a_i(n)e(alpha n)`, then exactly
\[
R_{ij}(N)=\int_0^1 A_i(\alpha)A_j(\alpha)e(-N\alpha)\,d\alpha.
\]
Thus the II/II term is still one specified Fourier coefficient of a product. Separate supremum or `L^2` bounds on `A_i,A_j` do not by themselves deliver an `o(N)` pointwise coefficient estimate.

## T09 — Heath-Brown identity and Type III: more flexible packets, same fixed-shift barrier

[literature] D. R. Heath-Brown introduced the generalized Vaughan identity in “Prime Numbers in Short Intervals and a Generalized Vaughan Identity”, *Canadian Journal of Mathematics* 34(6) (1982), 1365–1377, publication date 1982-12-01, DOI `10.4153/CJM-1982-095-9`, URL `https://doi.org/10.4153/CJM-1982-095-9`.

A convenient exact modern statement is D. H. J. Polymath, “New equidistribution estimates of Zhang type”, *Algebra & Number Theory* 8(9) (2014), 2067–2199, arXiv:`1402.0811`, DOI `10.2140/ant.2014.8.2067`, URL `https://arxiv.org/abs/1402.0811`. Its **Lemma 3.3**, equation (3-3), states on `[x,2x]`, for every integer `K>=1`,
\[
\Lambda=\sum_{j=1}^{K}(-1)^{j-1}{K\choose j}
\mu_{\le}^{*j}*1^{*(j-1)}*L,
\]
where `L(n)=log n` and `mu_<= (n)=mu(n) 1_{n<=(2x)^{1/K}}`. The same paper's overview explicitly says Heath-Brown's identity reduces prime-distribution problems to Type I, II and III families; Section 3 develops that decomposition.

[proved_lemma] Substituting this identity into *one* Lambda factor in `r2(N)` gives a finite sum of packets of the form
\[
\sum_{m_1\cdots m_j\, n_1\cdots n_j<N}
\gamma(m_1,\ldots,m_j,n_1,\ldots,n_j)
\Lambda\!\left(N-m_1\cdots m_j n_1\cdots n_j\right),
\]
where the `m_i` are truncated Möbius variables and the other factors carry `1`/`log` weights. Dyadic factor grouping can expose Type I/II/III ranges exactly as in distribution-in-progressions applications.

If Heath-Brown is applied to *both* Lambdas, the generic fixed-`N` constraint becomes
\[
\prod_i x_i+\prod_j y_j=N.
\]
The resulting Type III-looking pieces are multilinear in the factor variables, but their analytic target is a pointwise additive correlation, not an averaged discrepancy over moduli.

[literature + decision] D. H. J. Polymath Theorem 1.1 proves an exponent of distribution `1/2+7/300` for primes in arithmetic progressions to restricted smooth squarefree moduli, and its Type I/II/III machinery is specifically built for sums of discrepancies **over moduli**. This is powerful evidence that Heath-Brown packets admit deep bilinear/trilinear estimates in the correct distribution geometry, but it is not a theorem about the fixed product-shift sum above. Hence importing “Type III estimates” by name would silently change the problem. No known theorem located here turns those AP-distribution estimates into the required uniform fixed-even-`N` asymptotic.

Research decision: Heath-Brown identity offers parameter/range flexibility but does not, on its own, cross the binary Goldbach pointwise barrier. The bottleneck should be stated as an estimate for the resulting fixed-shift packet, rather than as a need for a more elaborate identity.

## T10 — literature search for a theorem that actually has the fixed-shift geometry

[literature] Current status check: Gautami Bhowmik and Lasse Grimmelt, “The exceptional set of the Goldbach problem”, arXiv:`2607.27282`, first submitted 2026-07-29 and current in August 2026 (arXiv URL `https://arxiv.org/abs/2607.27282`). It explicitly states that binary Goldbach remains unanswered. Its numbering in the current HTML is useful here:

- **Proposition 4.1 (Vinogradov–Vaughan)**: the classical pointwise minor-arc bound for `S(alpha)` quoted in T07.
- **Lemma 4.2**: combines that `L^infty` estimate with Parseval to obtain a mean-square estimate for binary-Goldbach minor-arc Fourier coefficients.
- **Theorem 4.3 (Chudakov–van der Corput–Estermann)**: `|E(X)| <<_A X (log X)^(-A)` for every fixed `A`.
- **Theorem 5.1 (Montgomery–Vaughan)**: there exists `delta>0` with a genuine power-saving exceptional-set estimate.

The survey says explicitly that after Proposition 4.1, the argument reaches binary Goldbach by mean square plus Chebyshev, hence loses a set of target `N`; subsequent power-saving work improves the size of this exceptional set rather than making it empty. This is directly relevant negative evidence for the proposed “standard Type-II estimate should be enough pointwise” route.

[literature] Historical primary source: H. L. Montgomery and R. C. Vaughan, “The exceptional set in Goldbach's problem”, *Acta Arithmetica* 27 (1975), 353–370, DOI `10.4064/aa-27-1-353-370`, URL `https://doi.org/10.4064/aa-27-1-353-370`. The current Bhowmik–Grimmelt survey cites its **Lemma 5.5** for an absolute-value bound on generalized singular-series perturbation terms. Its achievement is a power-saving exceptional set, not a pointwise theorem for every even `N`.

[literature, conditional] A genuinely fixed-shift prime-correlation theorem does exist under an extra exceptional-zero hypothesis: Kaisa Matomäki and Jori Merikoski, “Siegel Zeros, Twin Primes, Goldbach's Conjecture, and Primes in Short Intervals”, *International Mathematics Research Notices* 2023(23), 20337–20384, published 2023-04-10, DOI `10.1093/imrn/rnad069`, arXiv:`2112.11412`, URL `https://arxiv.org/abs/2112.11412`. Their abstract and **Theorems 1.3–1.4** give asymptotic formulae for
\[
\sum_{n\le X}\Lambda(n)\Lambda(\pm n+h)
\]
uniformly for shifts `h=O(X)` (with detailed ranges), assuming a sufficiently strong real zero of a primitive quadratic Dirichlet `L`-function. This is valuable calibration: the exact kind of pointwise shifted `Lambda` correlation needed by G11 is mathematically meaningful and can be proved when strong additional arithmetic structure is supplied. It is **not** an unconditional input available for every `N`.

[literature] Parity calibration: Jing-Run Chen, “On the representation of a larger even integer as the sum of a prime and the product of at most two primes”, *Scientia Sinica* 16 (1973), 157–176, DOI reported as `10.1360/YA1973-16-2-157`, proves every sufficiently large even integer is `p+P2`. This confirms how far sophisticated sieve/bilinear distribution can go pointwise while still allowing an almost-prime complementary factor. I use this only as structural context; it does not formally prove that the particular Vaughan `R4` estimate is equivalent to the classical sieve parity problem.

Search decision: I found no unconditional primary theorem whose hypotheses match the aggregate fixed-`N` packets `T_{M,K}(N)` from T05 uniformly in every dyadic range and with an asymptotic/error strong enough to force binary Goldbach. Modern Type I/II/III distribution estimates and classical Vinogradov–Vaughan minor-arc estimates have materially different averaging/oscillation hypotheses.

## T11 — exact target estimate isolated

[open] A robust target should **not** assert that `R4=o(N)` without identifying its main term, because the finite experiment shows `R4` can be macroscopic and the Vaughan pieces can cancel substantially. The correct target is an *evaluation* of the aggregate Type-II term (or each dyadic packet plus controlled recombination):
\[
R_4(N)=M_4(N;U,V)+o(N)
\]
uniformly for every sufficiently large even `N`, where `M_4` is an explicit arithmetic main term that, together with the Type-I main terms, yields `\mathfrak S(N)N`.

An equivalent packet-level sufficient goal would be to derive signed asymptotics/power-saving errors for
\[
T_{M,K}(N)=\sum_{m\sim M}\Lambda(m)\sum_{k\sim K}c_V(k)\Lambda(N-mk)
\]
through **all** dyadic ranges with `M,K` power-sized and `MK\lesssim N`, uniformly in `N`, with the total packet errors `o(N)` after summation. In a double Vaughan/Heath-Brown decomposition, the corresponding target is an asymptotic for the additive product equation packets `prod x_i + prod y_j=N` retaining their Möbius signs.

Fourier-equivalent formulation: after decomposing `S=sum_i A_i`, control the specified coefficient
\[
\int_{\mathfrak m}A_i(\alpha)A_j(\alpha)e(-N\alpha)\,d\alpha
\]
for every hard packet pair, **with the `e(-N alpha)` oscillation retained**. This is stronger/different than an `L^2` norm estimate for an individual packet and precisely avoids the fatal step of dropping the target phase.

No `candidate_breakthrough` is claimed: T11 is a sharp restatement of the missing estimate, not a proof of it.

## T12 — adversarial stress tests

### Hidden averaging

[proved_lemma] Bombieri–Vinogradov-style Type-I control averages over the internally generated modulus `q`, while `N` remains fixed; the `max_a` bound controls the chosen class `a=N mod q`. This averaging is legitimate for a pointwise target after separating `(q,N)>1`.

[open] The classical binary-minor-arc step instead obtains `sum_{N<=X}|r_m(N)|^2` and then uses Chebyshev. That is an average over the *Goldbach target itself*, and it is exactly what cannot be used to prove every `N`.

### Parity / signed information

[open] The coefficients `mu(d)` and `c_V(k)` carry signs. Upper-bound sieves or absolute-value estimates for the off-diagonal two-linear-form correlations erase these signs. Such bounds can establish scarcity/majorants but do not supply the signed cancellation required to evaluate `R4`. Chen's `p+P2` theorem is consistent with this structural parity-style limitation.

### Uniformity

[open] A final theorem needs constants and error savings uniform for **every sufficiently large even N** and for all dyadic parameter ranges introduced by the identity. An estimate valid for almost all shifts, for fixed shift as `X->infinity`, or after averaging `N` is not enough. Matomäki–Merikoski demonstrates uniform `h=O(X)` only under a Siegel-zero hypothesis; this cannot be used unconditionally.

### Sign / positivity

[proved_lemma] No individual Vaughan piece is positive. In particular `R4` has an outer minus sign but `c_V(k)` changes sign, and the finite experiment shows large cancellation among `R2,R3,R4`. Therefore a proof cannot argue “main positive Type I minus small Type II” unless it first proves the relevant sign or asymptotic; neither is currently available.

### Convergence / finite identities

[proved_lemma] Vaughan and Heath-Brown decompositions used here are finite identities, so there is no analytic convergence gap in the decomposition itself. For the classical binary singular series, the Euler factors away from the finitely many primes dividing `N` differ from `1` by `O(p^{-2})`, so the corresponding product tail is absolutely convergent for fixed `N`. This does not address the minor-arc/fixed-shift error.

### Prime powers

[proved_lemma] Weighted `r2(N)` counts prime powers as well as primes. The number of non-prime prime powers `p^j<=N`, `j>=2`, is `O(N^{1/2})`; fixing such a first summand determines the second summand, and each product of von Mangoldt weights is at most `(log N)^2`. By symmetry, all representations with at least one non-prime prime power contribute
\[
O(N^{1/2}(\log N)^2)=o(N).
\]
Hence an eventual lower bound `r2(N)>=cN` with fixed `c>0` would imply an actual prime+prime representation for all sufficiently large `N`, after an explicit threshold. This finite-exception cleanup has not been carried out because the required asymptotic is missing.

### Boundary pieces

[proved_lemma] `|R1|<=U(log N)^2`; for any `U=N^theta` with fixed `theta<1`, this is `o(N)`. Similar boundary terms produced by dyadic cutoffs are harmless if their total support remains `N^{1-delta}` up to powers of `log N`. Thus the obstruction is not the short endpoint.

### Finite exceptions

[open] Even a fully rigorous asymptotic valid only for `N>=N0` would leave `4<=N<N0` to an explicit finite verification. No such threshold or finite verification is produced in G11. This is a required final step for any future claim of the full conjecture.

## T13 — conclusion of the stress test

[open] The single-Vaughan route successfully identifies standard Type-I pieces that plausibly fall to existing AP-distribution estimates while preserving fixed `N`, but its Type-II piece is a fixed-shift signed prime correlation for which the standard Vaughan bilinear exponential-sum bounds do not supply the needed pointwise asymptotic. Decomposing the second Lambda or using Heath-Brown's identity creates II/II or Type-III-like multilinear packets but does not remove the same additive fixed-shift obstruction.

[refuted] Therefore, within currently located unconditional technology, “apply Vaughan/Heath-Brown and invoke known Type I/II/III estimates” is **not** a route that controls all pieces pointwise. The missing theorem is a new fixed-Fourier-coefficient / shifted-product bilinear cancellation estimate uniform in every even `N`, not an identity manipulation.

## T14 — bibliographic numbering correction

[literature] Correction to T07: an earlier search extract abbreviated the numbering in the 2026 Bhowmik–Grimmelt survey as “Proposition 3 / Lemma 1 / Theorem 4 / Theorem 5”. Re-opening the current arXiv HTML shows the actual sectioned numbering is **Proposition 4.1 (Vinogradov–Vaughan)**, **Lemma 4.2**, **Theorem 4.3 (Chudakov–van der Corput–Estermann)**, and **Theorem 5.1 (Montgomery–Vaughan)**. T10 uses the corrected numbering. The mathematical content quoted in T07 is unchanged; only the theorem labels were corrected.

## T15 — final deliverable checkpoint before LWS completion

- `RESULT.md` has been written and re-read; `TRACE.md` and `RESULT.md` are both present as the only files in `outputs/G11/`.
- Independent PowerShell `Get-FileHash -Algorithm SHA256` for `RESULT.md` returned `f77ec3ab50a2fa3a01c3fafae1f0f9a0fc9927fed25e94a60809c4ad472ce1ef`, matching the Local Shell file-write/read hash.
- LWS CLI help was inspected rather than guessed. The required terminal mutation is `python -m lws child-complete goldbach-g11-260828 --completion-ref sha256:f77ec3ab50a2fa3a01c3fafae1f0f9a0fc9927fed25e94a60809c4ad472ce1ef` from the LWS repository.
- Research conclusion remains `open`; no `candidate_breakthrough`; blocker is the uniform fixed-`N` signed Type-II/III shifted-product correlation estimate described in RESULT.md.
- Goal plan has setup/decomposition/literature/stress steps completed and final-write active; after the LWS completion mutation, final-write and the durable session can be closed without additional mathematical changes.

