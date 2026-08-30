# G08 Result — frequency-localized transference for binary Goldbach

Overall status: **completed research branch; no proof of Goldbach claimed.**

## 1. Executive conclusion

The main outcome is a negative/structural result.

1. **[refuted]** For the bare Cramér rough-number model
   \[
   r_P(n)=\prod_{p<P}(1-1/p)^{-1}\mathbf 1_{p\nmid n},
   \]
   the inherited sufficient condition
   \[
   \|\widehat{\Lambda-r_P}\|_\infty=o\!\left(\sqrt{X/\log X}\right)
   \]
   on a dyadic interval is asymptotically impossible. Parseval plus the prime spikes force
   \[
   \|\widehat{\Lambda-r_P}\|_\infty\ge \|\Lambda-r_P\|_2\gg \sqrt{X\log X}
   \]
   when `P` is a sufficiently small fixed power of `X` (in particular in the small-power regime relevant to the current Cramér-model technology).

2. **[proved_lemma]** Replacing the uniform Fourier norm by ordinary phase-blind weaker norms does not repair the problem. If
   \(A=\widehat a\), \(B=\widehat b\), \(F=A-B\), \(G=A+B\), with
   \(a=\Lambda\mathbf 1_I\), \(b=r_P\mathbf 1_I\), then for every measurable frequency partition \(\mathbb T=\bigcup_jE_j\),
   \[
   \sum_j\|F\|_{L^2(E_j)}\|G\|_{L^2(E_j)}
   \ge \left|\int_{\mathbb T}F\overline G\right|
   =\left|\sum_{n\in I}a(n)^2-\sum_{n\in I}b(n)^2\right|.
   \]
   Standard PNT/Mertens plus an upper-bound/fundamental-lemma estimate for rough numbers give, for sufficiently small fixed `P=X^delta`,
   \[
   \left|\sum a^2-\sum b^2\right|\gg X\log X.
   \]
   Hence **every** dyadic/local-\(L^2\) estimate obtained by taking absolute values and Cauchy–Schwarz is at least order \(X\log X\), whereas pointwise Goldbach transfer needs an error \(o(X)\). The same obstruction implies
   \[
   \|F\|_p\|G\|_q\ge \int|FG|\ge \left|\int F\overline G\right|\gg X\log X,
   \qquad 1/p+1/q=1,
   \]
   so a global Hölder-pair replacement cannot succeed either.

3. **[proved_lemma]** A weaker norm of `F` alone cannot generally control the pointwise self-convolution term. For \(1<p<2\), take the physical block \(f_M=\mathbf1_{[1,M]}\), whose Fourier transform is a Dirichlet kernel. Then
   \[
   (f_M*f_M)(M+1)=M,
   \qquad
   \|\widehat f_M\|_p^2\asymp M^{2-2/p}=o(M).
   \]
   At \(p=1\), the squared norm is only \(O((\log M)^2)\). For \(p\ge2\), direct pointwise control by \(\|F\|_p^2\) is no better because \(\|F\|_p\ge\|F\|_2\gg\sqrt{X\log X}\). Thus there is no simple `replace L-infinity by L-p` fix.

4. **[proved_lemma]** Frequency localization can still help only if it preserves **phase/sign cancellation**. For a smooth partition of unity \(\{\psi_j\}\), define
   \[
   H_j(\alpha)=\psi_j(\alpha)F(\alpha)(A(\alpha)+B(\alpha)).
   \]
   If one can establish
   \[
   \sum_j\sup_{m\in\mathcal M}
   \left|\int_{\mathbb T}H_j(\alpha)e(-m\alpha)\,d\alpha\right|=o(X)
   \tag{PS}
   \]
   for all admissible even targets \(m\) in the dyadic output range, and the chosen model convolution has a uniform positive main term \(\gg X\), then pointwise positivity transfers to the prime convolution. This is genuinely different from an absolute-energy norm because cancellation inside each block survives.

5. **[open]** No currently verified estimate supplies (PS) uniformly for every even target. Generic integration by parts does not help: the factor `1/m` for `m~X` is canceled by a Bernstein/trigonometric-polynomial derivative cost `O(X)`. The missing estimate is an arithmetic, phase-sensitive minor-arc/bilinear correlation bound, uniform in the target `m`.

So the useful answer to the G08 objective is:

> **Standard weaker phase-blind Fourier norms (global `L^p`, dyadic/local `L^2`, or absolute overlap norms) cannot deliver every-`N` positivity for the bare `Lambda-r_P` error by this route. A viable frequency-localized transference principle must retain signed Fourier cancellation; its missing input is a uniform bilinear/minor-arc correlation estimate, not another application of Hölder or Cauchy–Schwarz.**

No `candidate_breakthrough` is claimed.

## 2. Exact algebra behind the obstruction

Let `I=(X/2,X]` and let `a,b` be real functions supported on `I`. Write
\[
f=a-b,\qquad A=\widehat a,\quad B=\widehat b,\quad F=A-B,\quad G=A+B.
\]
For each integer target `m`, Fourier inversion gives
\[
(a*a-b*b)(m)
=\int_0^1F(\alpha)G(\alpha)e(-m\alpha)\,d\alpha.
\tag{2.1}
\]
Thus an absolute-value transference attempt yields
\[
|(a*a-b*b)(m)|\le\int_0^1|F(\alpha)G(\alpha)|\,d\alpha.
\tag{2.2}
\]
For a frequency partition \(\{E_j\}\),
\[
\int|FG|\le\sum_j\|F\|_{2,E_j}\|G\|_{2,E_j}.
\tag{2.3}
\]
But, independently of the partition,
\[
\begin{aligned}
\sum_j\|F\|_{2,E_j}\|G\|_{2,E_j}
&\ge \int|FG|\\
&\ge\left|\int F\overline G\right|\\
&=\left|\int (A-B)(\overline A+\overline B)\right|\\
&=\left|\sum_n(a(n)-b(n))(a(n)+b(n))\right|\\
&=\left|\sum_n a(n)^2-\sum_n b(n)^2\right|.
\end{aligned}
\tag{2.4}
\]
The cross terms cancel because `a,b` are real. Equation (2.4) is the central no-go inequality: **splitting frequencies cannot improve a phase-blind Cauchy upper bound below the mismatch of physical-space quadratic energies.**

For `a=Lambda_I`, the standard prime number theorem consequence is
\[
\sum_{n\in I}\Lambda(n)^2\sim |I|\log X.
\tag{2.5}
\]
For `b=r_{P,I}`, write
\[
C_P=\prod_{p<P}(1-1/p)^{-1}\sim e^\gamma\log P.
\]
Since `r_P` is either `0` or `C_P`,
\[
r_P(n)^2=C_P r_P(n).
\tag{2.6}
\]
A standard upper-bound sieve already gives `sum_I r_P(n)=O(X)` uniformly in a sufficiently small fixed-power roughness regime; hence
\[
\sum_{n\in I}r_P(n)^2=O(X\log P)=O(\delta X\log X)
\quad(P=X^\delta).
\tag{2.7}
\]
Taking `delta` sufficiently small compared with the constant in (2.5) makes (2.4) `>> X log X`.

This proves the no-go for phase-blind localized energy estimates without assuming any conjecture about primes.

## 3. Why the inherited uniform threshold is impossible for the bare model

**[proved_lemma]** Let `f=(Lambda-r_P)1_I` with `P<=X^(1/5)` and `I=(X/2,X]`. For primes `p` in `(3X/4,X]`, `p>P`,
\[
r_P(p)=C_P\sim e^\gamma\log P,
\qquad
\Lambda(p)=\log p=(1+o(1))\log X.
\]
Since `e^gamma/5<1`, the difference has size `>=c log X` on a positive-proportion subinterval's primes, for some absolute `c>0` once `X` is large. The PNT supplies `>>X/log X` such primes, so
\[
\|f\|_2^2\gg (X/\log X)(\log X)^2=X\log X.
\]
Parseval on the torus gives
\[
\|\widehat f\|_2=\|f\|_2,
\]
and because the torus has measure one,
\[
\|\widehat f\|_\infty\ge\|\widehat f\|_2\gg\sqrt{X\log X}.
\]
Therefore the old target `o(sqrt(X/log X))` cannot hold for the bare Cramér model.

This does **not** contradict the current literature estimate `<< X R^(-1/3)`, which is vastly larger than this Parseval floor for the permitted parameters.

## 4. What remains viable: phase-sensitive localization

Equation (2.1) shows that the actual error coefficient can be small even when `int |FG|` is huge, because the factor `e(-m alpha)` and the internal phases of `F,G` can cancel.

A non-tautological future route would therefore have to exploit arithmetic structure separately on blocks. One possible target is:

- major arcs: prove a signed asymptotic or sufficiently accurate local model for each block;
- minor arcs: prove a uniform-in-`m` cancellation estimate for the bilinear Fourier product `F(A+B)`;
- sum the signed block errors and keep the total `o(X)`.

The criterion (PS) packages exactly what such a proof would need. It is weaker in spirit than controlling `F` uniformly frequency-by-frequency, because `F` may be large where its product with the other factor oscillates favorably. But (PS) is a **correlation norm tied to the convolution problem**, not an ordinary stand-alone `L^p` norm of the prime/model error.

**[refuted] Generic smoothness shortcut.** If `H_j` is smooth on a block, integration by parts yields schematically
\[
\left|\int H_j(\alpha)e(-m\alpha)d\alpha\right|
\lesssim m^{-1}\|H_j'\|_1
\]
(up to cutoff boundary terms). For trigonometric polynomials generated by numbers of size `X`, Bernstein-type derivative bounds cost `O(X)`. Since `m~X`, there is no automatic saving. Arithmetic cancellation must enter somewhere.

## 5. Relation to current primary literature

**[literature]** Lasse Grimmelt and Joni Teräväinen, *The Exceptional Set in Goldbach's Problem with two Chen Primes*, arXiv:2508.16400v2, submitted 2025-08-22 and revised 2026-07-29, DOI `10.48550/arXiv.2508.16400`, https://arxiv.org/abs/2508.16400.

Relevant exact locations:

- **Theorem 1.2** (“Fourier-approximating primes by Cramér model”): under
  \[
  \exp((\log N)^{1/2})\le R^{40}\le P\le N^{1/5}
  \]
  and no relevant exceptional zero, there is an arithmetic `E` with
  \[
  \sup_\alpha\left|\sum_{N/2<n\le N}(\Lambda(n)-r_P(n)-E(n))e(\alpha n)\right|
  \ll NR^{-1/3},
  \]
  together with a physical-space bound on `E`.
- **Theorem 7.9**, especially equation **(7.21)**, gives the full Fourier-approximation statement (and includes the exceptional-zero case separately).
- **Definition 2.4** defines the paper's approximation notion in an exceptional-set sense.
- **Lemma 4.2** (“Fourier-closeness implies approximately equal”) converts Fourier closeness into additive approximation by a Bessel/Cauchy–Schwarz argument over the bad target set. Its proof obtains control for all but a power-saving number of targets, not uniformly for every target.

Thus the current primary result is fully compatible with the G08 obstruction: it is designed to obtain an **exceptional-set theorem**, and its averaging over target sums is precisely the ingredient unavailable when one asks for pointwise positivity at every even `N`.

### Important `E` caveat

The Parseval lower bound above was proved for the **bare** error `Lambda-r_P`. Theorem 1.2/7.9 actually approximates `Lambda-r_P-E` unconditionally, while noting that under GRH `E` can be omitted. I have **not** proved that every possible `E`-corrected error obeys the same `sqrt(X log X)` lower bound. Nor would adding a sign-changing `E` automatically preserve a positive model convolution. Any future `r_P+E` pointwise-transfer proposal must re-check both:

1. the physical-space quadratic-energy mismatch after `E` is inserted; and
2. uniform positivity of the corrected model convolution.

Claim status for extending the no-go wholesale to arbitrary `E`: **[open]**.

## 6. Finite diagnostic

**[finite_verified]** A modest pure-Python FFT experiment was saved as:

- `outputs/G08/experiment_fft_pure.py`
- `outputs/G08/experiment_fft_pure.json`

It used prime-only logarithmic weights on `(X/2,X]` and normalized rough-number models for `X=512,1024,2048,4096,8192`. The diagnostic is not evidence for an infinite theorem, but it stress-tested the proposed inequalities.

Observed trends:

- the absolute overlap `int |F||G| / X` increased from about `1.75` to `2.66`;
- the dyadic local-Cauchy sum divided by `X` increased from about `1.94` to `2.90`;
- the exact Parseval energy-difference lower bound divided by `X` was about `1.44, 1.72, 2.08, 2.50, 2.41`;
- sub-`L^2` norms of the prime exponential sum on this tiny range looked roughly square-root-scale rather than exhibiting the much smaller major-arc-only scaling that an optimistic global-Hölder shortcut would require.

These observations agree with, but do not prove, the analytic phase-blind obstruction.

## 7. Unresolved blockers

1. **[open] Uniform signed minor-arc correlation.** Need a bound of size `o(X)` for
   \[
   \int_{\mathfrak m}F(\alpha)(A(\alpha)+B(\alpha))e(-m\alpha)d\alpha
   \]
   uniformly for every admissible even `m`, or an equally strong blockwise substitute.
2. **[open] Major-arc/block matching at pointwise precision.** Any decomposition must preserve a uniformly positive main term and control every structured secondary term, including exceptional-zero phenomena.
3. **[open] `E`-corrected model.** If the literature's correction `E` is retained, both positivity and the energy/no-go analysis must be redone for the corrected model.
4. **[open] No hidden averaging.** Existing exceptional-set transference gains strength by summing/Bessel over target `m`; a proof for every `m` cannot use that averaging unless it is replaced by a genuinely uniform estimate.
5. **[open] Finite exceptions.** Even a rigorous asymptotic pointwise theorem would still require an explicit finite verification or separate argument below its effective threshold.

## 8. Stress-test checklist

- **Averaging:** explicitly identified as the gap between Lemma 4.2 and every-`N` positivity.
- **Parity:** no claim that rough-number positivity alone breaks the parity barrier; the missing signed correlation is at binary-Goldbach difficulty.
- **Uniformity:** all desired final estimates are stated uniformly in the target `m`; current literature does not provide this.
- **Sign/phase:** phase-blind estimates are proved insufficient; any viable route must preserve signed cancellation.
- **Convergence:** all Fourier integrals here are finite trigonometric-polynomial identities, so no limiting interchange is hidden.
- **Prime powers:** using von Mangoldt rather than prime-only weights would require the usual separate removal of prime-power contributions in a positive result; no such positive result is claimed here.
- **Finite exceptions:** unresolved and explicitly listed above.

## 9. Final claim inventory

- **[proved_lemma]** Parseval/prime-spike floor `||hat(Lambda-r_P)||_infty >> sqrt(X log X)` for the bare small-power Cramér model.
- **[refuted]** The inherited `o(sqrt(X/log X))` bare-model uniform Fourier target.
- **[proved_lemma]** Phase-blind global Hölder and arbitrary frequency-partition local-`L^2` Cauchy bounds are bounded below by the physical quadratic-energy mismatch and cannot be `o(X)` in the small-power regime.
- **[proved_lemma]** `L^p`, `p<2`, of an error transform alone does not control individual self-convolution coefficients; Dirichlet-kernel counterexample.
- **[proved_lemma]** Signed blockwise criterion (PS) is sufficient for pointwise transfer if the model convolution has a uniform positive main term.
- **[refuted]** Generic integration-by-parts/Bernstein localization as a source of the required power saving.
- **[literature]** Grimmelt–Teräväinen arXiv:2508.16400v2 supplies power-saving Fourier approximation and exceptional-set transference, not every-target positivity.
- **[heuristic]** Random-like minor-arc phases could make signed coefficients `o(X)` despite large absolute energy; this is motivation only.
- **[open]** Uniform phase-sensitive bilinear/minor-arc estimates strong enough for every even target.
- **[candidate_breakthrough]** none claimed.

**Bottom line:** G08 rules out a broad class of tempting “weaker Fourier norm” shortcuts and isolates the surviving target as a phase-sensitive, target-uniform bilinear correlation problem. This is useful narrowing, but it does not prove or disprove the Goldbach conjecture.
