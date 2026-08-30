# G317 RESULT — fixed-target spectral theory is strong enough for Hecke coefficients, but Möbius fails the automorphic coefficient interface

Date: 2026-08-30  
Durable child: `goldbach-g317-260830`  
Logical session: `s_7ef9aaaf64ac3a24ff4a9d06`

## Verdict

**THEOREM NEAR-MISS / NEGATIVE CERTIFICATE.** There is a genuine and very strong spectral object for the *automorphic analogue* of the current Goldbach obstruction: classical and modern GL(2) shifted-convolution theory gives spectral decompositions and power-saving bounds for every fixed additive shift when the two arithmetic sequences are Hecke/Whittaker coefficients of fixed automorphic representations.

That favorable fixed-shift theory does **not** apply to the actual Route118/Route121 target. The first exact obstruction is earlier than any Kuznetsov, spectral-large-sieve, zero-mode, or family-count issue:

\[
\boxed{\mu(n)\text{ is not the unramified Hecke/Whittaker coefficient sequence required by the cited GL(1)/GL(2) spectral theorems.}}
\]

The identity
\[
\sum_{n\ge1}\mu(n)n^{-s}=1/\zeta(s)
\]
does not repair this. It says that Möbius is the coefficient sequence of the **reciprocal** of an automorphic GL(1) L-function, not that it is the Fourier/Whittaker sequence of an automorphic representation.

Consequently, no audited Poincaré-series, shifted-convolution, GL(2) spectral, or multiple-Dirichlet-series theorem gives a proved saving for
\[
\sum_m\mu(m)\Lambda(N-qm)
\quad\text{or}\quad
\sum_{a,b}\mu(a)\mu(N-ab)W(a,b)
\]
for every prescribed even `N`.

Goldbach remains **OPEN**.

---

## 1. The actual fixed-N object that must be encoded

Route118 gives
\[
\mathcal P_R(N)=\sum_q c_R(q)S_q(N),
\qquad
S_q(N)=\sum_{m<N/q}\mu(m)\Lambda(N-qm),
\]
with selector support consisting of the isolated atom `q=1` and a subpower band `q>R`. Expanding von Mangoldt exactly,
\[
\boxed{S_q(N)=\sum_{dk+qm=N}\mu(d)\mu(m)\log k.}
\tag{1}
\]

Route121/126 supplies the adversarial localization test. An ordinary smooth q-localizer can isolate `q=1`; an ordinary k-localizer can then isolate `k=2`. Writing `N=2M`, the inherited post-BV slice is, up to already-controlled endpoints,
\[
\boxed{
-(\log2)\sum_d\mu(d)\mu(M-d)1_{M-d\ {m odd}}.
}
\tag{2}
\]
This is an every-fixed-`M` additive two-Möbius correlation.

Any localization-stable spectral theorem proposed for (1) therefore has to survive (2). The useful question is whether fixed-shift spectral theory itself can do that.

---

## 2. Positive benchmark: fixed shift is not the fatal issue

Blomer–Harcos give exactly the type of spectral theorem one would want **if the two signs were automorphic coefficients**.

For fixed cuspidal automorphic representations `pi_1,pi_2`, arbitrary fixed integer `h>0`, arbitrary scale `Y`, and smooth weights, their Theorem 1 spectrally decomposes
\[
\sum_{m+n=h}
\frac{\lambda_{\pi_1}(|m|)\lambda_{\pi_2}(|n|)}{\sqrt{|mn|}}
W_1(m/Y)W_2(n/Y).
\]
Their equation (5), using `theta=7/64`, yields
\[
\boxed{
\sum_{m\pm n=h}\lambda_{\pi_1}(|m|)\lambda_{\pi_2}(|n|)
W_1(m/Y)W_2(n/Y)
\ll h^{7/64}Y^{1/2}(hY)^\varepsilon,
}
\tag{3}
\]
uniformly in `h`.

On the central analogue of (2), `h\asymp Y\asymp N`, this is
\[
\boxed{N^{1/2+7/64+\varepsilon}=N^{39/64+\varepsilon}.}
\tag{4}
\]
Since `39/64=0.609375`, (4) is far smaller than the Goldbach target `N/log N`.

Thus a crucial diagnosis is:

> **The fixed target is compatible with existing spectral theory when the arithmetic coefficients are automorphic. The obstruction is the Möbius coefficient class, not merely the fact that `N` is fixed.**

Blomer–Jana–Nelson's 2025 global theorem strengthens this diagnosis. Their Theorem 3 gives an exact fixed-`b` spectral decomposition over a number field and permits finite-place test functions; the discussion following it explicitly explains how to encode general linear conditions `alpha n_1+beta n_2=d` and local congruence conditions. So gcd/parity layers are not the fundamental obstacle either.

---

## 3. Exact local no-go: Möbius is not a GL(2) Hecke sequence

Here is a reusable elementary obstruction.

At an unramified prime `p` of a normalized `PGL_2` Hecke eigenform, write `lambda(p^r)` for the Hecke coefficients. The local Euler factor gives
\[
\sum_{r\ge0}\lambda(p^r)X^r
=\frac1{1-\lambda(p)X+X^2},
\]
so
\[
\lambda(p^{r+1})=\lambda(p)\lambda(p^r)-\lambda(p^{r-1}),
\qquad \lambda(1)=1.
\tag{5}
\]
If `lambda(p^r)=mu(p^r)` for all `r`, then
\[
\lambda(p)=-1,
\qquad
\lambda(p^2)=0.
\]
Equation (5) forces
\[
\boxed{\lambda(p^3)=(-1)\cdot0-(-1)=1,}
\]
whereas
\[
\boxed{\mu(p^3)=0.}
\]
Contradiction.

For general unramified GL(2) central character `omega`, the recurrence is
\[
\lambda(p^{r+1})
=\lambda(p)\lambda(p^r)-\omega(p)\lambda(p^{r-1}).
\]
Matching `mu(p)=-1` and `mu(p^2)=0` first forces `omega(p)=1`, and then again forces `lambda(p^3)=1`.

For GL(1), an unramified Hecke character has local coefficients `chi(p)^r`; a nonzero coefficient at `p` therefore cannot be followed by `0` at `p^2`.

Hence:

\[
\boxed{
\text{Möbius cannot be the unramified Hecke coefficient sequence of any fixed GL(1) or GL(2) representation of the type required here.}
}
\tag{6}
\]

A finite exact checker of the recurrence gives the forced PGL2 prime-power sequence
\[
1,-1,0,1,-1,\ldots
\]
versus Möbius
\[
1,-1,0,0,0,\ldots,
\]
with the first forced mismatch at `p^3`.

This identifies the **first illegal equation** in a direct spectral application:
\[
\boxed{
\mu(n)\ \Longrightarrow\ \lambda_\pi(n).
}
\tag{7}
\]
No cited shifted-convolution theorem permits (7).

---

## 4. Why `1/zeta` does not supply the missing automorphic form

The exact Dirichlet series
\[
M(s)=\sum_n\frac{\mu(n)}{n^s}=\frac1{\zeta(s)}
\]
is analytically important, but it has the wrong representation-theoretic role.

An automorphic L-function has local factors whose reciprocal is a finite Euler polynomial. The Möbius sequence occurs in that reciprocal polynomial for zeta; it is not the Whittaker coefficient sequence of the underlying GL(1) representation. Shifted-convolution spectral theorems start from products of automorphic forms and then read off their Whittaker/Fourier coefficients. They do not accept coefficients of the inverse of an L-function as arbitrary replacements.

The continuous Eisenstein spectrum does not change this. In Blomer–Harcos the Eisenstein spectral coefficients are divisor sums. In Hoffstein–Hulse the continuous part of the shifted Dirichlet series even has poles related to zeros of zeta, but those reciprocal-zeta factors occur in the **spectral normalization/parameter**, not as the physical sequence `mu(n)` in the shifted summation variable.

Differentiating Eisenstein families similarly creates divisor/log-divisor coefficients. Recovering `Lambda` or `mu` exactly from them requires Möbius inversion or reciprocal Euler factors and returns the same obstruction.

---

## 5. Actual Poincaré-series object and where the Möbius analogue stops

Hoffstein–Hulse give a concrete Poincaré construction for automorphic coefficients. If `f,g` are modular forms with Fourier coefficients `a(m),b(m)`, their basic fixed-shift series is
\[
D(s;h)=\sum_{m\ge1}\frac{a(m+h)\overline{b(m)}}{m^{s+k-1}}.
\tag{8}
\]
They use the Poincaré series
\[
P_h(z;s)=
\sum_{\gamma\in\Gamma_\infty\backslash\Gamma}
(\Im\gamma z)^s e^{-2\pi i h\gamma z}
\tag{9}
\]
(with a two-parameter regularization because of exponential growth) so that a triple-product/inner-product computation produces (8). Their Proposition 5.1 gives meromorphic continuation of the fixed-`h` shifted Dirichlet series and a convergent spectral expression in the indicated strips.

The formal Möbius analogue
\[
D_\mu(s;h)=\sum_{n\ge1}\frac{\mu(n+h)\mu(n)}{n^s}
\tag{10}
\]
exists in its absolute-convergence half-plane, but the HHR bridge stops before spectral expansion: there are no fixed automorphic forms `f,g` in the cited framework whose Fourier coefficients are the two Möbius factors. Therefore the inner product that produces (8) has no legal Möbius substitute.

Similarly one can formally write
\[
Z_\mu(s,w)=\sum_{h\ge1}\frac{D_\mu(s;h)}{h^w},
\tag{11}
\]
but merely writing a multiple Dirichlet series does not confer the HHR meromorphic continuation.

A genuinely useful new theorem would be, for example, a uniform continuation/bound of the schematic form
\[
D_\mu(1/2+\varepsilon+it;h)
\ll_\varepsilon h^\varepsilon(1+|t|)^C
\tag{12}
\]
with suitable pole and smoothing control. Mellin inversion would then give square-root-type cancellation in fixed-shift Möbius correlations. But (12) is essentially a fixed-shift Chowla-strength input; it is not supplied by the current automorphic spectral theorems.

---

## 6. Prime–Möbius orientation does not avoid the coefficient obstruction

Keeping
\[
S_q(N)=\sum_m\mu(m)\Lambda(N-qm)
\tag{13}
\]
does not produce one automorphic coefficient and one harmless weight:

- `mu` is the coefficient sequence of `1/zeta`, not a Whittaker sequence;
- `Lambda` is the coefficient sequence of `-zeta'/zeta`, not a Hecke/Whittaker sequence.

Expanding `Lambda` is exact and yields the two-Möbius form (1). Thus either orientation retains a nonautomorphic reciprocal/logarithmic-derivative coefficient.

Because ordinary q/k localization exposes (2), a localization-stable spectral theorem cannot claim to exploit the selector band without also solving this fixed-target atom. The cited automorphic theorems would solve the corresponding **Hecke** atom, but equation (7) is unavailable.

---

## 7. Fixed-N and averaging audit

There are two different quantifier issues, and they should not be conflated.

**Fixed shift:** not fatal for automorphic coefficients. Blomer–Harcos Theorem 1 is uniform for arbitrary fixed `h>0`; Hoffstein–Hulse Proposition 5.1 treats fixed `h`; Blomer–Jana–Nelson Theorem 3 treats fixed nonzero `b`.

**Averaged shift:** Hoffstein–Hulse Theorem 1.3 introduces a real `h`-average in its double shifted series and obtains a square-root-of-family-length type estimate for automorphic Fourier coefficients. This averaging cannot be specialized to a prescribed Goldbach target after inserting Möbius, and positive Cauchy/BDH extraction would destroy the two signs in exactly the manner prohibited by Route126.

Thus the wrong-averaging-quantifier issue remains a guardrail for multiple-Dirichlet-series averages, but the direct fixed-shift spectral route already fails earlier at the coefficient interface.

---

## 8. Quantitative ledger

Target throughout:
\[
\boxed{o(N/\log N)}
\]
for **every fixed even `N`**.

| Item | Length / family | Best audited implication |
|---|---:|---|
| Route121 q=1,k=2 central atom | `~N` terms | actual Möbius correlation remains open |
| Same geometry with fixed automorphic Hecke coefficients | `h~Y~N` | BH (5): `N^{39/64+eps}` |
| Margin of automorphic benchmark | — | power saving `N^{-25/64+eps}` relative to size `N` |
| HHR fixed-shift `D(s;h)` | one prescribed `h` | meromorphic/spectral continuation for automorphic Fourier coefficients only |
| HHR Theorem 1.3 | shift `h` is genuinely summed; total length `xy/Q` | `Q^{theta-1/2+eps} L y^{1+eps}(y/x)^eps`, but coefficient hypothesis fails for Möbius |
| BJN Theorem 3 | one fixed `b`, spectral family on RHS | exact decomposition, flexible finite-place conditions, still Whittaker/Hecke inputs |
| BJN Theorem 5 | `1<=b<=X/2`, window `Y` | strong fixed-shift bound for fixed Hecke–Maaß forms, not Möbius |
| Route118 q correction band | subpower many q | no benefit may be taken by ordinary localization because q=1 is an isolated atom |

**Net proved saving from the cited spectral literature on the actual Möbius target: none.** The failure occurs before the attractive exponents can be imported.

---

## 9. Primary-source ledger

### Blomer–Harcos
Valentin Blomer and Gergely Harcos, *The spectral decomposition of shifted convolution sums*, Duke Math. J. 144 (2008), 321–339; primary arXiv `math/0703246`.

- **Theorem 1, arXiv PDF p.2:** exact spectral decomposition for arbitrary fixed `h>0`, arbitrary `Y`, fixed cuspidal PGL2 representations, smooth Sobolev-controlled weights.
- **Equation (5), p.3:** `h^theta Y^{1/2}(hY)^eps`, `theta=7/64`, uniform in `h`.
- **Theorem 2, p.3:** fixed-shift Dirichlet-series spectral decomposition.
- **Remark 2, p.3:** extension to arbitrary level and `ell_1m +/- ell_2n=h`; finite-level complications do not change the Hecke coefficient requirement.
- Primitive/nonprimitive residue classes are not the theorem's organizing variable; the basic theorem is an additive fixed-shift identity.

### Hoffstein–Hulse
Jeff Hoffstein and Thomas A. Hulse, *Multiple Dirichlet Series and Shifted Convolutions*, J. Number Theory 161 (2016), 457–533; primary arXiv `1110.4868`.

- **Theorem 1.3, arXiv PDF p.6:** multiple shifted sum over `h`, automorphic normalized coefficients `A,B`, smooth compact support, `y>>x>>1`, `ell_i~L<<Q^{1/2}`.
- **Proposition 5.1, p.29:** fixed-`h` shifted Dirichlet series with modular-form coefficients `a(m_1)\bar b(m_2)`, meromorphic continuation and spectral expression; additional stated `ell_1,ell_2,h` conditions for the displayed averaged residue bound.
- Their construction explicitly starts from modular forms and a regularized Poincaré series; the shift may be fixed, but the coefficient sequences are not arbitrary.

### Blomer–Jana–Nelson
Valentin Blomer, Subhajit Jana and Paul D. Nelson, *Local integral transforms and global spectral decomposition*, Geom. Funct. Anal. 35 (2025), 1051–1107; primary arXiv `2404.10692`.

- **Theorem 3, arXiv PDF p.6:** exact fixed-`b` global spectral decomposition for cuspidal PGL2 representations over a number field; outside the finite ramified set, coefficients are spherical Whittaker values, explicitly identified with Hecke eigenvalues.
- The discussion immediately following Theorem 3 allows general linear equations and local congruence conditions through finite-place test functions.
- **Theorem 5, p.8:** fixed level-one Hecke–Maaß forms, `1<=Y<=X/10`, `1<=b<=X/2`, explicit fixed-shift bound.
- Again there is no primitive-residue restriction that blocks the Goldbach geometry first; the obstruction is that `mu` is not an allowed outside-`S` Hecke sequence.

---

## 10. Reusable statement

### Automorphic-coefficient interface no-go

Let `T(N)` be any fixed-target Route118/Route121 block which, after ordinary q/k localization, contains a nontrivial smooth portion of
\[
\sum_{u+v=M}\mu(u)\mu(v)W(u,v).
\]
A shifted-convolution theorem whose arithmetic inputs are required to be Fourier/Whittaker/Hecke coefficients of **fixed unramified GL(1) or GL(2) automorphic representations** cannot be applied to `T(N)` by identifying Möbius with `1/zeta` coefficients.

**Proof.** At every unramified GL1 prime the coefficient sequence is geometric, contradicting `mu(p)=-1,mu(p^2)=0`. At every unramified GL2 prime the Hecke recurrence, together with those first two Möbius values, forces the coefficient at `p^3` to equal `1`, contradicting `mu(p^3)=0`. Therefore Möbius is not an admissible Hecke/Whittaker input. The cited fixed-shift spectral decompositions require exactly such automorphic inputs. `1/zeta` is a reciprocal L-function and does not alter this coefficient mismatch. QED.

This is a **theorem-interface no-go**, not an impossibility theorem for every conceivable spectral construction. A future method could still succeed by producing a new automorphic/spectral object whose coefficients encode Möbius indirectly while preserving both signs and fixed `N`, or by exploiting the one exact nonlocal signed q-aggregate in a manner not stable under atom localization. No such theorem was found here.

## Goldbach

**OPEN.** G317 supplies a sharp negative certificate and a positive automorphic benchmark, not a proof of binary Goldbach.
