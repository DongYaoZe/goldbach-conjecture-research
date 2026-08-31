# G552 RESULT — heavy d=1 H4 sharpens to a fixed-target completed projector plus a ratio-twisted localization theorem

Date: 2026-08-31

## Verdict

**STRUCTURAL SHARPENING / ANALYTIC NEGATIVE. Goldbach remains OPEN.**

G552 independently rederived the heavy `d=(Bu,k)=1` H4 algebra before reading G539, then audited the available fixed-target prime/Möbius, Titchmarsh, dispersion, Guo/KMT and reflected-Liouville interfaces.

No unconditional arbitrary-logarithmic deletion of the heavy d=1 component was found.

The main new sharpening is that the obstruction has **two distinct layers**:

1. even after complete `(k,E)` reassembly, one needs a new fixed-target Möbius–prime theorem with the possible exceptional-character main kept explicit;
2. the actual H4 packet is one dyadic factor cell, and smooth localization introduces nonzero **ratio-Mellin twists**. A theorem only for the completed zero twist does not return a component estimate.

Thus the correct theorem target is not merely “prove the completed prime projector cancels”; it must be stable under the exact factor-localization twists.

---

## 1. Independent d=1 algebra

Before reading Route219/232/234 or G538/G539, G552 independently froze

`outputs/G552/PRECHECK.md`

with SHA-256

`6910425eaa261e18b37e905a90fe7a9196570d64914377a6b240d4b1f22e6f11`.

Starting from

\[
kE+Bun=C,
\qquad (Bu,k)=1,
\]

set

\[
\boxed{m=C-Bun=kE.}
\tag{552.1}
\]

Then

\[
\boxed{(Bu,m)=(Bu,C-Bun)=(Bu,C).}
\tag{552.2}
\]

Moreover, because `m=kE` and `(Bu,k)=1`, one has the stronger d=1 identity

\[
\boxed{(Bu,E)=(Bu,C).}
\tag{552.3}
\]

Let

\[
g=(Bu,C),
\qquad Bu=ga,
\qquad C=gC_0,
\qquad E=gE_0.
\]

On nonzero Möbius support `E` is squarefree, so `(g,E_0)=1`, and the equation becomes

\[
\boxed{kE_0+an=C_0,}
\tag{552.4}
\]

with

\[
(a,k)=1,
\qquad(a,E_0)=1.
\]

Thus every nontrivial residual gcd in the heavy d=1 layer is an exact divisor of the fixed adversarial target and can be extracted before analytic estimation.

This is a useful normalization, but it does not remove the localized Möbius coefficient.

---

## 2. Completed coprime projector, including the endpoint atom

For positive integers `q,m`, define

\[
\mathcal P_q(m)
:=
\sum_{kE=m\atop(k,q)=1}
\mu(E)\log k.
\]

Möbius inclusion-exclusion gives exactly

\[
\boxed{
\mathcal P_q(m)
=
\sum_{r|(q,m)}\mu(r)\Lambda(m/r)
+\mathbf 1_{m|q}\mu(m)\log m.
}
\tag{552.5}
\]

The endpoint atom is genuine and cannot be dropped from the algebraic identity.

For H4, `q=Bu` and `m=C-Bun`; by (552.2), the divisor correction depends only on

\[
r|(Bu,C).
\]

Hence the completed macroscopic d=1 packet is a fixed-target divisor correction of Möbius–prime correlations.

### Endpoint atom on the heavy bulk

On the assigned macroscopic factor cell,

\[
k\asymp K,
\qquad E\asymp Q,
\qquad KQ\asymp C,
\]

so `m=kE\asymp C`. Actual H4 has `B,X=N^{o(1)}` and `BXY\asymp C` with macroscopic `Y`, hence

\[
Bu\ll BX=o(C)\asymp o(m).
\]

Therefore, for sufficiently large `N`,

\[
\boxed{m>Bu,}
\]

and the endpoint atom in (552.5) is absent throughout the macroscopic heavy bulk. It remains an exact guardrail for boundary states where this size separation is unavailable.

---

## 3. One dyadic factor cell is not a prime projector

For smooth factor localizers define

\[
\mathcal P_{q;K,Q}(m)
=
\sum_{kE=m\atop(k,q)=1}
\mu(E)\log k\,W_K(k)W_Q(E).
\tag{552.6}
\]

There is no componentwise identity

\[
\mathcal P_{q;K,Q}(m)
=
\text{localized prime weight}+\text{small error}
\]

with a uniformly negligible deterministic error.

Already for `q=1` and `m=p_1p_2` with distinct primes,

\[
\mathcal P_1(p_1p_2)=\Lambda(p_1p_2)=0,
\]

whereas a cell selecting `(k,E)=(p_1,p_2)` contributes

\[
-\log p_1.
\]

The cancellation to zero uses other factor cells:

\[
-\log p_1-\log p_2+\log(p_1p_2)=0.
\]

Thus cross-cell cancellation can be of full main scale. A whole completed reflected convolution estimate cannot be assigned to one physical `(K,Q)` component without an additional localization theorem.

---

## 4. Exact ratio-Mellin localization interface

The localization obstruction can be written exactly.

For real `\tau`, define

\[
\boxed{
\mathcal P_q^{(\tau)}(m)
:=
\sum_{kE=m\atop(k,q)=1}
\mu(E)\log k
\left(\frac{k}{E}\right)^{i\tau}.
}
\tag{552.7}
\]

For `q=1` and `\Re s>1`,

\[
\boxed{
\sum_{m\ge1}
\frac{\mathcal P_1^{(\tau)}(m)}{m^s}
=
-\frac{\zeta'(s-i\tau)}{\zeta(s+i\tau)}.
}
\tag{552.8}
\]

At `\tau=0`, this is `-\zeta'(s)/\zeta(s)`, so the coefficient is exactly `\Lambda(m)`. For every nonzero ratio twist the numerator and denominator are shifted in opposite directions and the coefficients are no longer prime-supported.

A PowerShell exact check gives a nonzero composite coefficient at `m=35`, `\tau=1`.

A legal smooth dyadic weight in `k,E` may be written in the coordinates

\[
m=kE,
\qquad z=\log(k/E),
\]

and Fourier/Mellin inversion decomposes it into rapidly decaying pieces of the schematic form

\[
m^{it_0}\mathcal P_q^{(\tau)}(m).
\]

The common `m^{it_0}` is absorbed into the legal smooth reflected weight; the genuinely new localization parameter is `\tau`.

Therefore:

\[
\boxed{
\text{the zero-twist completed projector is only one Mellin frequency of the actual H4 cell.}
}
\tag{552.9}
\]

This is the precise additional localization theorem required by the task.

---

## 5. First missing theorem: completed fixed-target Möbius–prime cancellation

On the macroscopic bulk the endpoint atom vanishes, so (552.5) gives

\[
\boxed{
\mathcal P_{Bu}(C-Bun)
=
\sum_{r|(Bu,C)}\mu(r)
\Lambda\left(\frac Cr-\frac{Bu}{r}n\right).
}
\tag{552.10}
\]

Thus a natural completed theorem is

\[
\boxed{
\sum_{u\asymp X}\mu(u)
\sum_{n\asymp Y}\mu(n)
\sum_{r|(Bu,C)}\mu(r)
\Lambda\left(\frac Cr-\frac{Bu}{r}n\right)
W_{u,n,r}
=
M_{\rm exc}(C)+O_A(XY(\log N)^{-A}).
}
\tag{552.11}
\]

Here the Goldbach target `C` is fixed and adversarial; there is no target average.

On the clean face `(Bu,C)=1`, the core is already

\[
\boxed{
\sum_{u\asymp X}\mu(u)
\sum_{n\asymp Y}\mu(n)
\Lambda(C-Bun)W_{u,n}.
}
\tag{552.12}
\]

No audited current theorem proves this fixed-target reflected Möbius–prime estimate with arbitrary logarithmic saving.

---

## 6. Second missing theorem: ratio-twist stability for the actual component

Even a proof of (552.11) does not return one factor cell. A theorem sufficient for the physical component is:

for every fixed `A>0`, some fixed `D=D(A)`, and every legal smooth transformed localizer, uniformly for

\[
|\tau|\le(\log N)^D,
\]

prove

\[
\boxed{
\sum_{u\asymp X}\mu(u)
\sum_{n\asymp Y}\mu(n)
\mathcal P_{Bu}^{(\tau)}(C-Bun)
W_{\tau}(u,n)
=
M_{\rm exc}^{(\tau)}(C)
+O_A(XY(\log N)^{-A}).
}
\tag{552.13}
\]

Fourier/Mellin inversion then reconstructs the original `(K,Q)` cell without borrowing cancellation from other cells.

This is strictly stronger than (552.11): `\tau=0` is only the completed prime face.

G552 therefore identifies the first genuinely new **component-localized** theorem as the fixed-target ratio-twisted projector estimate (552.13).

---

## 7. Current theorem interfaces do not close (552.11) or (552.13)

### Assing–Blomer–Li

Their uniform Titchmarsh theorem controls

\[
\sum\Lambda(n)\tau(\sigma n+f)
\]

with arbitrary logarithmic error, and their character-convolution extension replaces `\tau` by `\chi_1*\chi_2` for two fixed primitive characters of polylogarithmic conductor. The G552 second coefficient is neither class.

Their later Kloosterman theorem allows arbitrary transformed coefficients only after the specific dispersion/Kuznetsov transformation has produced its stated reciprocal phase. It is not a pre-Cauchy theorem allowing an arbitrary localized Möbius coefficient to replace the divisor function.

**No direct attachment.**

### Lichtman shifted primes

The source explicitly describes cancellation of Möbius on primes for each fixed shift as a conjectural problem and proves it after averaging over shifts. G552 has a fixed large reflection `C-Bun`, not a free shift average.

**No direct attachment.**

### Circle / dispersion / Kloosterman

Ordinary separated circle norms return the critical physical scale, while a first Cauchy in a Möbius-bearing family spends the sign that must produce the saving. No audited reciprocal/spectral theorem attaches before this sign-spending step to the exact fixed-target localized projector.

**No current pre-Cauchy saving found.**

### Mangerel reflected Liouville

The unconditional fixed-reflection theorem proves only strict non-extremality

\[
\left|\sum_{n<N}\lambda(n)\lambda(N-n)\right|<N-1
\]

for large `N`; it does not prove `o(N)` and does not localize cancellation to the H4 squarefree/factor component.

**Correct geometry, insufficient quantitative/component control.**

---

## 8. Good and bad exceptional-character branches

Let `q_0` be the possible Guo/KMT Landau–Page primitive real conductor and let `\Omega` be the relevant small-denominator cap. Set

\[
\rho_C:=\frac{q_0}{(q_0,C)}.
\]

### Good arithmetic branch

If

\[
\boxed{\rho_C>\Omega,}
\tag{552.14}
\]

then G538's exact divisor-target lemma implies every selected target `C/d`, including all d=1 gcd corrections, is arithmetically nonexceptional.

Thus

\[
M_{\rm exc}^{(\tau)}(C)=0
\]

on this branch.

This removes the exceptional-main hazard, but does not solve the fixed-reflection/localization theorem.

### Bad heavy branch

If

\[
\boxed{\rho_C\le\Omega,}
\tag{552.15}
\]

then the heavy `d=1` target `C` itself is exceptional. Exceptional-target sparsity cannot remove it because its physical divisor weight is one.

On the exact aligned subbranch `q_0|C`, for a quadratic exceptional character and unit variables,

\[
\boxed{
\chi(n)\chi(E)=\chi(-Bu\,k).
}
\tag{552.16}
\]

The exceptional phase is therefore constant in the inner affine parameter. It must not be erased by principal centering.

---

## 9. Can the outer `mu(u) log k` cancel the aligned exceptional main?

There is a conditional positive diagnostic.

Suppose a future component-compatible KMT theorem extracts the aligned exceptional main in the genuinely factorized smooth form

\[
M_{\rm exc}
\sim
\sum_{u\asymp X}\mu(u)\chi(u)
\sum_{k\asymp K,(k,Bu)=1}
\chi(k)\log k\,A_u(k),
\tag{552.17}
\]

where `A_u(k)` has size and total variation comparable to the inner fiber length `T` times a fixed polylogarithmic localizer norm.

Then Pólya–Vinogradov, partial summation and the coprimality divisor expansion give schematically

\[
\sum_{k\asymp K,(k,Bu)=1}
\chi(k)\log k\,A_u(k)
\ll
T\,d(Bu)\sqrt{q_0}(\log N)^C,
\tag{552.18}
\]

where `d(Bu)` denotes the divisor function.

Relative to the trivial k-mass `KT`, this saves

\[
\boxed{
\frac{d(Bu)\sqrt{q_0}(\log N)^C}{K}.
}
\tag{552.19}
\]

Hence a legally extracted exceptional main would be arbitrary-log negligible on a sufficiently long-k subrange such as

\[
K\gg d(Bu)\sqrt{q_0}(\log N)^{A+C}.
\tag{552.20}
\]

This does **not** prove a uniform H4 deletion:

1. current KMT/Guo input does not provide the required pointwise component-localized extraction (552.17);
2. H4 does not uniformly guarantee (552.20); `K=C/Q` may be too short compared with the aligned exceptional conductor.

The outer `\mu(u)` cannot simply be assumed to save the main, because `\mu(u)\chi(u)` is precisely a potentially pretentious exceptional direction.

So the bad branch must retain an explicit exceptional term.

---

## 10. PowerShell exact validation

The task forbids Python, so G552 used

`outputs/G552/CHECKER.ps1`.

It verifies:

- 14,400 completed-projector `(q,m)` cases;
- 20,000 reflected gcd cases;
- the exact composite cross-cell cancellation witness;
- 29,232 exact d=1 solutions for `(Bu,E)=(Bu,C)`;
- a nonzero composite coefficient for the `\tau=1` ratio twist.

Final line:

`ALL G552 CORE ALGEBRA CHECKS PASSED`.

---

## 11. Final classification

| Claim | G552 verdict |
|---|---|
| independent d=1 algebra before G539 | **PASS / frozen** |
| `m=C-Bun=kE` and `(Bu,m)=(Bu,C)` | **proved exact** |
| d=1 sharpening `(Bu,E)=(Bu,C)` | **proved exact** |
| completed coprime projector + endpoint atom | **proved exact** |
| endpoint atom live on macroscopic heavy bulk | **NO; absent by size** |
| one `(K,Q)` cell equals a localized `Lambda` weight | **FALSE** |
| localization discrepancy is automatically small | **FALSE** |
| ratio-Mellin twisted projector is the exact localization interface | **YES** |
| ABL/Titchmarsh directly estimates the component | **NO** |
| current fixed-shift Möbius-on-primes theorem estimates it | **NO** |
| Guo good branch removes exceptional main | **YES, but core still open** |
| exceptional main may be principal-centered away | **NO** |
| long-k character cancellation can kill an already-extracted aligned main | **conditional subrange diagnostic** |
| Mangerel whole reflection deletes the H4 component | **NO** |
| completed fixed-target theorem (552.11) proved | **NO** |
| ratio-twisted component theorem (552.13) proved | **NO** |
| unconditional heavy d=1 H4 deletion | **NOT PROVED** |
| Goldbach conjecture | **OPEN** |

## Bottom line

G552 does not close H4. It sharpens the live obstruction from a generic reflected two-Möbius problem to the following two-stage theorem deficit:

\[
\boxed{
\text{fixed-target Möbius–prime cancellation with explicit exceptional main}
}
\]

followed by

\[
\boxed{
\text{uniform ratio-Mellin stability strong enough to recover one physical factor cell.}
}
\]

Any future parent synthesis should keep these two interfaces separate. A theorem only for the fully reassembled prime projector is insufficient for the actual dyadic H4 component.