# G268 TRACE — circle method attack B (hostile duplicate)

Date: 2026-08-30
Role: adversarial / independent duplicate
Durable child: `goldbach-g268-260830`
Logical session: `s_45b357a8227d68cea4ea6663`

## Scope / independence fence

- Read `tasks/G268.md` and `00_RESEARCH_PROTOCOL.md`.
- Read project routes 082, 085, 111, 116, 117, 118, 120, 121, 122 because they define the current centered/selector obstruction and the circle-method comparison point.
- Did **not** read G267, `outputs/G267/RESULT.md`, or `outputs/G267/TRACE.md`.
- No Lean/lake commands were run. No push was performed.
- All writes for this child are confined to `outputs/G268/`.

## Source hashes read

- `tasks/G268.md`: `5f05f0e467c4ca84e9da91896816a95457716b68a10b1afcd5f70bcc31e3cfc3`
- `00_RESEARCH_PROTOCOL.md`: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- Route085: `741e96f37a5a77c9107f5be92b237b24f8bf23e248013ada9e54f3c25057c55f`
- Route111: `fd13a3e30755e0222c2b477323a76a60b358bceda04ff275ae018334fa1e85ea`
- Route116: `b0715d4554c9390c11117c47ca9dffd92c1b09c20881475ea467eb0667e0a952`
- Route117: `0327a2ba1c239a9c366b7a7ac6196fef4e1876c20faaa404df8a2d26930dd3ba`
- Route118: `39d2753d51674a508fdf45cc87417fda1809d127184a74589e9663020730401f`
- Route120: `4e124cda8b9f536865a03ce3a7473cde5c3a21186038a15dda09d4158110d9df`
- Route121: `821b316fb705ba603c24aab7bad33fd54ee7635d54fbe5ac47df1e783866e871`
- Route122: `1370455d5a8841fde8fab1c2cb4c6e11b13185162fd34378752960187f20c801`
- Route082: `2217baad4f125e9146a816c48cda363e046691ebb2468a26f8a2936f4ee235e6`

## 1. Exact circle objects audited

Write

\[
S_\Lambda(\alpha)=\sum_{n<N}\Lambda(n)e(n\alpha),\qquad
S_\mu(\alpha)=\sum_{n<N}\mu(n)e(n\alpha),
\]
\[
S_{\nu_R}(\alpha)=\sum_{n<N}\nu_R(n)e(n\alpha),\qquad
\nu_R(n)=\mu(n)1_{s_R(n)\le R},\quad R=e^{(\log\log(3N))^3}.
\]

Route116's surviving face is exactly
\[
\mathcal P_R(N)=\int_0^1S_\Lambda(\alpha)S_{\nu_R}(\alpha)e(-N\alpha)\,d\alpha.
\]
A major/minor split therefore does not manufacture a new averaging parameter. It only splits the single Fourier coefficient at the already fixed target `N`.

Route085's centered minor is
\[
\mathcal R_{\rm cent,\mathfrak m}(N)
=\int_{\mathfrak m}S_\Lambda(\alpha)
\bigl(S_\Lambda(\alpha)+\mathfrak S(N)S_\mu(\alpha)\bigr)e(-N\alpha)\,d\alpha.
\]
Thus any separated norm estimate sees the binary `S_Lambda^2` minor immediately.

## 2. Direct L2 audit

Parseval gives exactly
\[
\|S_\Lambda\|_2^2=V_\Lambda:=\sum_{n<N}\Lambda(n)^2,
\quad
\|S_\mu\|_2^2=\sum_{n<N}\mu(n)^2\le N,
\quad
\|S_{\nu_R}\|_2^2\le N.
\]

At the standard prime-weight scale `V_Lambda ~ N log N` (used only as the favorable benchmark for the norm audit):

- Route116 Cauchy: `sqrt(V_Lambda)*sqrt(N) ~ N sqrt(log N)`, missing `N/log N` by `log(N)^(3/2)`.
- Route085 binary term: `V_Lambda ~ N log N`, missing by `log(N)^2`.
- Route085 prime–Möbius term: `sqrt(V_Lambda N) ~ N sqrt(log N)` (times the harmless `S(N)` polylog factor), still too large.
- Coupling before Cauchy does not help because Minkowski gives `||S_Lambda+S(N)S_mu||_2 <= sqrt(V_Lambda)+S(N)sqrt(N)`, still prime-weight size.

Even granting an unrealistically favorable selector-density improvement `||S_nu||_2^2 <= N/log R`, Route116 would give
\[
N\sqrt{\log N/\log R},
\]
whose ratio to `N/log N` is `(log N)^(3/2)/(log R)^(1/2) -> infinity` because `log R=(log log N)^3`.

## 3. Hölder interpolation audit

Consider any two-factor minor coefficient `T=integral_m A B e(-N alpha)`.
Suppose one tries to use a log-saved sup bound on `A` together with its L2 norm. For `p>=2`, put `theta=1-2/p`. Interpolation gives
\[
\|A\|_p\le \|A\|_2^{1-\theta}\|A\|_\infty^\theta,
\]
while the conjugate exponent `p'<=2` has only the generic bound `||B||_{p'}<=||B||_2` on the unit circle.
Hence
\[
|T|\le \|A\|_2\|B\|_2
\left(\frac{\|A\|_\infty}{\|A\|_2}\right)^\theta.
\]
For length-`N` sums, a Davenport/Vaughan-shaped logarithmic sup `N/log^K N` is still larger than the L2 scale `N^(1/2) polylog(N)` by `N^(1/2-o(1))`. Therefore every `theta>0` makes the numerical bound worse; `theta=0`, i.e. Cauchy, is the optimal member of this black-box family.

This also removes the possible loophole `p=p(N)->2`: the ratio `||A||_infty/||A||_2` tends to infinity by a power of `N` under any fixed-log sup estimate, so any positive interpolation weight is non-improving.

## 4. L4 audit

Grant the favorable standard fourth-moment scale
\[
\|S\|_4\ll N^{3/4}(\log N)^C
\]
for a length-`N` arithmetic sum. Then:

- `(4,4/3)` Hölder plus only an L2 bound for the `4/3` norm gives `N^(5/4) polylog`, a power deficit `N^(1/4)` relative to the `N/log N` target.
- `(4,4,2)` with the minor-arc indicator gives `N^(3/2) polylog` because the usual minor arcs have measure `1-o(1)`, a power deficit `N^(1/2)`.
- Interpolating an arbitrary-log sup bound into the L4 norm only adds fixed logarithmic savings and cannot remove `N^(1/4)`.

Thus L4 does not bridge the binary two-factor shortage; it is quantitatively worse than L2 x L2.

## 5. Sup audit / threshold

Using `||B||_1<=||B||_2`, a sup bound on the prime factor gives
\[
|T|\le \|S_\Lambda\|_{\infty,\mathfrak m}\sqrt N.
\]
To reach `o(N/log N)` this route would need
\[
\|S_\Lambda\|_{\infty,\mathfrak m}=o(N^{1/2}/\log N),
\]
not merely `N/log^K N` for every fixed `K`.

Using a sup bound on the Möbius/selector factor and `||S_Lambda||_1<=sqrt(V_Lambda)` instead requires, at the standard scale,
\[
\|S_{\nu_R}\|_\infty=o(N^{1/2}/(\log N)^{3/2}).
\]
An arbitrary fixed logarithmic Davenport saving from a length-`N` trivial scale `N` is still power-wise far from this threshold.

## 6. Opening Lambda before Cauchy

For the `q=1` core, Route121/111 gives dyadic pieces of
\[
T_{D,K}(N)=\sum_{d\asymp D}\mu(d)
\sum_{k\asymp K}(\log k)\mu(N-dk),
\qquad DK\lesssim N,
\]
with `D` at or above the square-root collar on the hard side.

Cauchy in `d` yields
\[
|T_{D,K}|^2\le D\sum_{k_1,k_2\asymp K}
(\log k_1)(\log k_2)
\sum_{d\asymp D}\mu(N-dk_1)\mu(N-dk_2).
\]
This does create an internal averaging variable `d`, but the required off-diagonal input is now a uniform two-linear-form Möbius correlation with common intercept `N` and slopes `k_1,k_2` that may grow with `N`. The target remains fixed; no target averaging has appeared. Route122 explains why current common-shift polynomial-Möbius theorems do not furnish this fixed-target uniformity.

Cauchy in `k` is worse: expanding the square creates four Möbius factors in `(d_1,d_2,k)`.

Averaging over `N` itself would be a genuinely new averaging source, but an almost-all-`N` second moment cannot be specialized to every even `N` without a separate exceptional-set elimination theorem. That would no longer be a pointwise Goldbach proof.

## 7. Localization-stable hard slice

Route121 allows ordinary smooth/dyadic `q` localization to isolate the `q=1` atom. If one also localizes in `k`, the fixed `k=2` slice is a parity-restricted fixed-target two-Möbius sum of the form
\[
-(\log2)\sum_{N^{1/2}L^{-B}<d<N/2}
\mu(d)\mu(N/2-d)1_{N/2-d\ \mathrm{odd}}.
\]
A two-factor circle representation for this slice has both L2 norms `<=N^(1/2)`, so Cauchy is `O(N)`, still a factor `log N` above the required `N/log N`; L4/sup choices lose powers of `N` as above. Thus any theorem stable under these ordinary localizers has silently required a fixed-target Chowla-strength slice.

## 8. Final conclusion of exploration

Circle-method major/minor language is useful for locating the obstruction but, with only separated L2/L4/sup information, it does not improve Routes085/116. The best black-box Hölder choice is Cauchy, which remains above the target by logarithmic factors; all attempts to inject higher moments or log-saved sup norms pay a positive `N` power. The only potentially productive next step must therefore preserve arithmetic coupling before absolute values and supply a genuinely mixed/fixed-target correlation theorem, not another separated Fourier norm.
