# G317 TRACE — automorphic/spectral encoding of the fixed-target prime–Möbius / two-Möbius core

Date: 2026-08-30
Durable child: `goldbach-g317-260830`
Logical session: `s_7ef9aaaf64ac3a24ff4a9d06`
Session run: `r_b193cec610f98422af23aa52`

## Scope and discipline

Read independently:
- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G317.md`;
- current parent syntheses Routes116–126.

No sibling RESULT/TRACE identified as an independent duplicate was used. No Lean/lake command was run. No push was performed. All writes are confined to `outputs/G317`.

The task is to test whether the surviving fixed-even-target objects
\[
S_q(N)=\sum_{m<N/q}\mu(m)\Lambda(N-qm)
\]
or
\[
\sum_{a,b}\mu(a)\mu(N-ab)W(a,b)
\]
enter a genuine Poincaré-series / shifted-convolution / GL(2) spectral theorem, or whether the Möbius coefficient is outside the automorphic coefficient interface.

## Parent target reconstructed

Route116 leaves the reflected prime-selector face
\[
\mathcal P_R(N)=(\Lambda\oplus\nu_R)(N).
\]
Route118 gives the exact selector expansion
\[
\mathcal P_R(N)=\sum_q c_R(q)S_q(N),
\qquad
S_q(N)=\sum_{m<N/q}\mu(m)\Lambda(N-qm),
\]
and after expanding `Lambda=mu*log`,
\[
S_q(N)=\sum_{dk+qm=N}\mu(d)\mu(m)\log k.
\]
The actual-modulus Type-I collar has already been removed.

Route121 identifies the hard atom. Since the selector support contains `q=1` and no `2<=q<=R`, an ordinary q-localizer can isolate `q=1`; a further ordinary k-localizer can isolate `k=2`. For even `N=2M`, that slice is, after the exact parity rewrite,
\[
-(\log2)\sum_{d}\mu(d)\mu(M-d)1_{M-d\text{ odd}}
\]
over the inherited post-BV interval (with harmless endpoints). This is an every-fixed-`M` two-Möbius additive correlation. Route126 therefore forbids treating localization-stable estimates as if selector averaging had made this atom disappear.

## Primary source 1 — Blomer–Harcos fixed-shift spectral decomposition

Downloaded the primary arXiv source `math/0703246` and extracted `bh-src/Spectral_071028H.tex`.

Valentin Blomer and Gergely Harcos, *The spectral decomposition of shifted convolution sums*, Duke Math. J. 144 (2008), 321–339.

### Theorem 1, arXiv PDF pp. 2–3

For arbitrary cuspidal automorphic representations `pi_1,pi_2` of full-level `PGL_2`, smooth weights `W_1,W_2`, every arbitrary integer shift `h>0`, and arbitrary scale `Y>0`, they spectrally decompose
\[
\sum_{m+n=h}
\frac{\lambda_{\pi_1}(|m|)\lambda_{\pi_2}(|n|)}{\sqrt{|mn|}}
W_1(m/Y)W_2(n/Y).
\]
The spectral side has the coefficient `lambda_tau(h)/sqrt(h)`. Their equation (5), using Kim–Sarnak `theta=7/64`, gives for smooth compactly supported weights
\[
\sum_{m\pm n=h}\lambda_{\pi_1}(|m|)\lambda_{\pi_2}(|n|)
W_1(m/Y)W_2(n/Y)
\ll h^\theta Y^{1/2}(hY)^\varepsilon,
\]
uniformly in `h>0`.

This is crucial: **fixed shift is not itself the spectral obstruction**. If the two Möbius signs in the Route121 atom were honest Hecke eigenvalues, a central block with `h=M~Y~N` would be bounded by
\[
N^{1/2+7/64+\varepsilon}=N^{39/64+\varepsilon},
\]
which is power-negligible relative to `N/log N`.

Theorem 2 (same source, p.3) gives a spectral decomposition of the associated fixed-shift Dirichlet series for `m-n=h`, again with `lambda_pi1(m)lambda_pi2(n)` coefficients. Remark 2 states that the method extends to arbitrary level and more general constraints `ell_1 m +/- ell_2 n=h`; this is relevant to finite-place/parity restrictions but does not change the coefficient class.

## Primary source 2 — Hoffstein–Hulse Poincaré / multiple Dirichlet series

Downloaded arXiv `1110.4868` and extracted `hhr-src/HoffsteinHulse10312015.tex`.

Jeff Hoffstein and Thomas A. Hulse, *Multiple Dirichlet Series and Shifted Convolutions*, J. Number Theory 161 (2016), 457–533.

Their modular forms `f,g` have Fourier coefficients `a(m),b(m)`. The basic single shifted series is
\[
D(s;h)=\sum_{m\ge1}\frac{a(m+h)\overline{b(m)}}{m^{s+k-1}}.
\]
The actual Poincaré series used to generate the shift is
\[
P_h(z;s)=\sum_{\gamma\in\Gamma_\infty\backslash\Gamma}
(\Im\gamma z)^s e^{-2\pi i h\gamma z},
\]
with a two-parameter approximation needed because this sign choice grows exponentially. The spectral computation is an inner-product/triple-product construction using the automorphic forms `f,g`.

### Proposition 5.1, arXiv PDF p.29

For fixed `h`,
\[
D(s;h)=\sum_{m_1\ell_1=m_2\ell_2+h}
\frac{a(m_1)\overline{b(m_2)}}{(m_2\ell_2)^{s+k-1}}
\]
has meromorphic continuation from `Re s>1` deep into the plane, with a convergent spectral expression in the indicated strips. The residues contain spectral Fourier coefficients `rho_j(-h)`. Thus HHR also genuinely handles a fixed shift when the input sequences are automorphic Fourier coefficients.

### Theorem 1.3, arXiv PDF p.6

Their double shifted series sums over `h`; the resulting smoothed sum
\[
S_Q(x,y)=\sum_{\ell_1m_1=\ell_2m_2+hQ}
A(m_1)\overline{B(m_2)}G_1(m_1/y)G_2(m_2/x)
\]
has the quoted `Q^{theta-1/2+eps} L y^{1+eps}(y/x)^eps` bound under `y>>x>>1`, `ell_i~L<<Q^{1/2}`. This theorem creates useful shift averaging, but its coefficients remain normalized automorphic Fourier coefficients. It therefore cannot be imported by merely replacing `A,B` with Möbius.

## Primary source 3 — current Blomer–Jana–Nelson global spectral theory

Downloaded arXiv `2404.10692` and extracted `bjn-src/shifted_convolution.tex`.

Valentin Blomer, Subhajit Jana and Paul D. Nelson, *Local integral transforms and global spectral decomposition*, Geom. Funct. Anal. 35 (2025), 1051–1107.

### Theorem 3, arXiv PDF p.6

For cuspidal automorphic `pi_1,pi_2` on `PGL_2` over a number field, finite ramified set `S`, fixed nonzero `b`, and compactly supported local test function `h`, they give an exact spectral decomposition of
\[
\sum_{n_1-n_2=b} W_{\pi_1}^{(S)}(n_1)\overline{W_{\pi_2}^{(S)}(n_2)}h(n_1,n_2).
\]
Immediately before the theorem, the source identifies the outside-`S` Whittaker value with the Hecke eigenvalue `lambda_pi^{(S)}(b)` (up to the standard norm factor). After Theorem 3 they explain how local tests encode general linear constraints `alpha n_1+beta n_2=d` and finite-place congruence conditions.

Thus modern adelic flexibility repairs neither issue: it can preserve a fixed target and encode gcd/congruence layers, but the arithmetic input away from finitely many places is still a spherical Whittaker/Hecke coefficient sequence.

### Theorem 5, arXiv PDF p.8

For fixed level-one Hecke–Maaß eigenforms `f,g`, fixed smooth `V`, `1<=Y<=X/10`, and `1<=b<=X/2`,
\[
\mathcal S(X,Y,b)=\sum_n\lambda_f(n+b)\lambda_g(n)V((n-X)/Y)
\]
satisfies
\[
\mathcal S(X,Y,b)
\ll \frac{X^{1+\varepsilon}}{Y}(Y^{1/2}+b^{1/2})
\min\left(b^\theta,1+\frac{Yb^{1/4}}X\right).
\]
Again: a strong fixed-shift theorem exists, but only for Hecke coefficients.

## Exact local coefficient obstruction

The first illegal identification in a direct automorphic route is
\[
\boxed{\mu(n)\stackrel{\text{illegal}}{=}\lambda_\pi(n)}
\]
for a fixed automorphic representation `pi`.

Here is an elementary local certificate. At every unramified prime of a normalized `PGL_2` Hecke eigenform, the local generating function has denominator
\[
1-\lambda(p)X+X^2,
\]
so
\[
\lambda(p^{r+1})=\lambda(p)\lambda(p^r)-\lambda(p^{r-1}),
\quad \lambda(1)=1.
\]
If this sequence matched Möbius at that prime, then `lambda(p)=-1` and `lambda(p^2)=0`. The recurrence then forces
\[
\lambda(p^3)=(-1)\cdot0-(-1)=1,
\]
whereas `mu(p^3)=0`. Contradiction.

The same argument works for a general unramified GL(2) central character `omega`: the recurrence is
\[
\lambda(p^{r+1})=\lambda(p)\lambda(p^r)-\omega(p)\lambda(p^{r-1}).
\]
Matching `mu(p)=-1` and `mu(p^2)=0` forces `omega(p)=1`, then again `lambda(p^3)=1`.

For GL(1), an unramified Hecke character has local coefficients `chi(p)^r`, so a nonzero coefficient at `p` cannot be followed by zero at `p^2`. Thus Möbius is not a fixed GL(1) automorphic coefficient sequence either.

An exact Python sanity check gave the forced PGL2 prime-power sequence `[1,-1,0,1,-1]`, versus Möbius `[1,-1,0,0,0]`; the first mismatch is at `p^3`.

This is stronger than the slogan “1/zeta is not automorphic enough.” The Dirichlet series identity
\[
\sum_{n\ge1}\frac{\mu(n)}{n^s}=\frac1{\zeta(s)}
\]
is true, but `1/zeta` is the **reciprocal** of an automorphic GL(1) L-function. Its coefficients do not become Whittaker coefficients of an automorphic form. The shifted-convolution theorems above require the latter.

## Why Eisenstein / continuous spectrum does not fix the input

The continuous spectrum in Blomer–Harcos has divisor-sum Hecke coefficients. HHR's continuation even develops poles related to zeros of zeta in its continuous term. Neither fact inserts Möbius as the physical arithmetic coefficient in the shifted convolution. A reciprocal zeta factor in a spectral normalization or denominator is a function of the spectral parameter; it is not a replacement for `mu(n)` in the summation index.

Similarly, differentiating an Eisenstein family produces divisor/log-divisor coefficients. Recovering `Lambda` or `mu` exactly requires Möbius inversion / reciprocal Euler factors and returns the nonautomorphic coefficient problem.

## Prime–Möbius orientation

Keeping
\[
S_q(N)=\sum_m\mu(m)\Lambda(N-qm)
\]
does not improve the automorphic interface. `Lambda` is the coefficient of `-zeta'/zeta`, not a Hecke/Whittaker coefficient sequence; `mu` is the coefficient of `1/zeta`. Expanding Lambda is exact and gives
\[
S_q(N)=\sum_{dk+qm=N}\mu(d)\mu(m)\log k,
\]
which makes the two nonautomorphic signs explicit. The q=1,k=2 localization returns the Route121 fixed-target atom.

Thus a theorem stable under ordinary q/k localization would have to estimate the hard two-Möbius atom. The automorphic fixed-shift theorems would indeed do so for Hecke coefficients, but the local recurrence certificate prevents substituting Möbius.

## Multiple-Dirichlet-series orientation

One can formally define
\[
D_\mu(s;h)=\sum_{n\ge1}\frac{\mu(n+h)\mu(n)}{n^s},
\qquad
Z_\mu(s,w)=\sum_{h\ge1}\frac{D_\mu(s;h)}{h^w}.
\]
These are legitimate formal Dirichlet series in their absolute-convergence regions. What is missing is precisely the HHR automorphic bridge: there are no fixed modular forms `f,g` whose Fourier coefficients are the two Möbius sequences, so there is no corresponding automorphic triple product/Poincaré inner product whose spectral expansion yields `D_mu`.

If one had, independently of automorphy, a uniform continuation/bound such as
\[
D_\mu(1/2+\varepsilon+it;h)\ll_\varepsilon h^\varepsilon(1+|t|)^C
\]
with suitable control of poles and smoothing, Mellin inversion would give square-root-type cancellation in smoothed fixed-shift Möbius correlations. This is a useful theorem interface, but it is essentially a fixed-shift Chowla-strength theorem rather than a consequence of existing GL(2) spectral theory.

HHR Theorem 1.3's average over `h` also cannot be used to recover an every-prescribed-`h` Möbius result by positivity/Cauchy: that loses the two signs and hits Route126's averaging-quantifier obstruction. More importantly, HHR never accepts Möbius as `A,B` in the first place.

## Quantitative ledger

Target: `o(N/log N)` for every fixed even `N`.

Hard diagnostic: q=1, k=2, central additive block of length `Y~h~N`.

- Hypothetical automorphic inputs: Blomer–Harcos (5) gives `N^{1/2+7/64+eps}=N^{39/64+eps}`. This beats `N/log N` by a fixed power (`25/64` before epsilon). So the fixed-target length/exponent geometry is favorable.
- Actual Möbius inputs: theorem hypotheses fail before the spectral decomposition. Rigorous saving imported from these theorems on the actual G317 target: **none**.
- HHR multiple-shift averaging: a real averaging variable exists (`h`), but the theorem is for automorphic Fourier coefficients; specializing an average to a prescribed Goldbach target is not licensed.
- BJN finite-place flexibility: congruence/gcd conditions and general linear forms can be encoded at finitely many places; this does not alter the outside-S Hecke coefficient requirement.
- Outer q family: Route118's surviving correction family is subpower, but q-localization can isolate q=1; no family-count gain may be claimed from spectral averaging without a genuinely nonlocal signed q theorem.

## Classification reached

1. Fixed-target shifted-convolution spectral theory is **not** intrinsically incompatible with fixed N: BH Theorem 1 is uniform in arbitrary fixed h and BJN Theorem 3 is fixed-b.
2. The exact first obstruction is the coefficient interface: Möbius is not a Hecke/Whittaker coefficient sequence of a fixed GL(1) or GL(2) automorphic representation.
3. The identity `mu <-> 1/zeta` does not bypass this; reciprocal L-function coefficients are not automorphic Fourier coefficients.
4. Existing Poincaré/multiple-Dirichlet-series constructions derive their continuation from products of automorphic forms with coefficients `a(m_1)b(m_2)`; the formal Möbius analogue has no cited automorphic source.
5. Any ordinary localization-stable spectral theorem for the Route118 aggregate still contains q=1,k=2 and hence needs a fixed-target two-Möbius result.
6. A specially weighted nonlocal q-aggregate remains logically open; this audit does not prove such a new spectral construction impossible.
7. Goldbach remains OPEN.

## Release validation

Pre-freeze `RESULT.md` SHA-256:
`D55C91942ACD219128847DF225E9F9DB480CBD5AE74EC669BD4CB3ED31BFDAB6`.

All G317-created artifacts are under `outputs/G317`; `git diff --check -- outputs/G317` returned clean and the Local Shell secret scan returned no findings. The final step rechecks this hash after setting `RESULT.md` read-only.
