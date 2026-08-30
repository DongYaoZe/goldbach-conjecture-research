# Corrections / qualifications to `session001-chat01-Goldbach conjecture.md`

This file preserves corrections without modifying the user's imported first-session note.

## C001 — exceptional-set exponent

Date identified: 2026-08-28

Status: **corrected literature claim**.

### Earlier statement

The first exploratory note treated Pintz's exponent `0.72` as the current power-saving exceptional-set record.

### Correction

Genheng Zhao, *The exceptional set of Goldbach problem and Linnik's constant*, arXiv:2511.05631v2, last revised 23 Jan 2026, states in Theorem 1.1 / the abstract that

\[
E(X)=O(X^{7/10}),
\]

with ineffective implied constant, where `E(X)` counts even integers below `X` not expressible as a sum of two primes.

Primary source: https://arxiv.org/abs/2511.05631

Therefore `0.72` is not the strongest scholarly primary-preprint exponent located in this research as of 2026-08-28. The dependable improvement located is `0.700` from Zhao v2.

### Further qualification

G03 also located an unrefereed website manuscript claiming `23/33 + epsilon ≈ 0.69697`; that manuscript explicitly leaves the correspondence between its computer certificate and the analytic inputs from Zhao/Pintz as a review boundary. It is therefore not promoted here as an established record.

### Consequence for the research map

This improves the known *cardinality* of the possible exceptional set but does not address the crucial logical gap from `few exceptions` to `no exception`. In the Pintz/Zhao architecture, large conductor classes and minor-arc outliers are counted rather than individually eliminated.

## C002 — what plain BV + lower linear sieve actually reaches

Date identified: 2026-08-28

Status: **mathematical correction, independently reproducible**.

### Earlier statement

The first exploratory note correctly observed that with Bombieri–Vinogradov level `D≈N^(1/2)` and sieve cutoff `z=N^(1/4-epsilon)`, the linear-sieve parameter satisfies `s>2`. It then suggested that a survivor could be a product of two large primes and used this to explain why the route naturally stops at `P2`.

### Correction

Roughness at `z=N^(1/4-epsilon)` does **not** imply `P2`. If all prime factors of `a<N` exceed `N^alpha`, roughness alone only gives `Omega(a)<1/alpha`. For `alpha<1/4`, four prime factors are still possible.

G04 supplied an explicit finite witness for `N=10^12`, `epsilon=0.01`, `z=N^0.24≈758.58`:

`761 * 769 * 773 * 787 = 356012480359 < 10^12`,

and every factor exceeds `z`. Hence the survivor is `P4`, not `P2`.

The exact plain-sieve feasibility condition is:

- lower linear-sieve positivity with level exponent `theta` requires `alpha<theta/2`;
- `N^alpha`-roughness forces `P_r` once `alpha>=1/(r+1)`;
- therefore plain lower sieve + roughness can force `P_r` only when `r+1>2/theta`.

For Bombieri–Vinogradov `theta=1/2`, the first possible `r` is `4`. Standard Richert weighting can reach `P3`; Chen reaches `P2` only after importing extra switching/arithmetic-distribution information.

### Stronger endpoint observation

Even a hypothetical natural full level `theta=1` leaves prime detection at `z=sqrt(N)` exactly at `s=2`, where the optimized dimension-one lower sieve function is zero. Thus merely strengthening Bombieri–Vinogradov/Elliott–Halberstam-style distribution up to exponent 1 cannot make the ordinary lower linear sieve prove Goldbach. The final `P1` obstruction is genuinely parity-sensitive.

Primary/expository checks used by G04 include D. R. Heath-Brown, *Lectures on sieves*, arXiv:math/0209360, and K. Matomäki–S. Zuniga-Alterman, *Weighted sieves with switching*, arXiv:2405.19063 / Math. Proc. Camb. Phil. Soc. 179 (2025).

## C003 — raw Cramér-model global Fourier threshold is unattainable

Date identified: 2026-08-28

Status: **mathematical qualification / route refuted for the raw error**.

### Earlier statement

The first exploratory note derived the sufficient condition

\[
\|\widehat{\Lambda-r_P}\|_\infty=o\!\left(\sqrt{N/\log N}\right)
\]

from a global `L^infinity x L^1` convolution comparison and proposed this as a concrete Fourier/Cramér target.

### Correction

The inequality is formally sufficient, but G02 and G08 independently showed that it is structurally impossible for the bare error `f=Lambda-r_P` in the present small-power roughness regime. On a compatible dyadic interval `I`, for `P=X^delta` with fixed `0<delta<=1/5`,

\[
\|f\|_2^2=(1-e^\gamma\delta+o(1))|I|\log X,
\]

so Parseval gives

\[
\|\widehat f\|_\infty\ge \|\widehat f\|_2=\|f\|_2\gg\sqrt{X\log X}.
\]

The required global sup target is therefore smaller than the unavoidable Parseval floor by a factor of order `log X`.

G02 also corrected a support-scale ambiguity: if both summands lie in `(X/2,X]`, the represented target is naturally around `3X/2` (more generally in `[X,2X]`), not the same endpoint `X`.

### Stronger no-go

Frequency partitioning followed only by absolute values and local `L^2` Cauchy–Schwarz cannot repair this. For `F=\widehat{a-b}` and `G=\widehat{a+b}`, every measurable partition satisfies

\[
\sum_j\|F\|_{2,E_j}\|G\|_{2,E_j}
\ge\left|\sum_n a(n)^2-\sum_n b(n)^2\right|
\asymp X\log X,
\]

again above the `X` Goldbach main scale. Ordinary phase-blind `L^p`/Hölder variants face the same quadratic-energy mismatch.

### Consequence for the research map

The Cramér/model route remains potentially useful only after replacing global magnitude control by a **phase-sensitive estimate of the specific fixed-target convolution coefficient**, for example a signed blockwise/bilinear minor-arc estimate. Current Grimmelt–Teräväinen technology includes an additional correction term `E` (and an exceptional-zero-corrected model), so the above no-go must not be overextended automatically to every corrected approximant.

Detailed derivations: `outputs/G02/RESULT.md` and `outputs/G08/RESULT.md`.
