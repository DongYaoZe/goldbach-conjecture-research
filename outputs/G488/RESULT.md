# G488 RESULT — Route205 transition-collar and equality-line audit

Date: 2026-08-30  
Durable child: `goldbach-g488-260830`  
Logical session: `s_493d0accf8af569ce3ea071b`

## Verdict

**NEGATIVE at the two equality lines and at genuinely logarithmic collars for the currently printed Irving input; POSITIVE only for a much thicker proof-level subpower shoulder. Goldbach remains OPEN.**

Work throughout on the Route205/Route200 primitive squarefree residual-free balanced Type-III packet
\[
Q=N^{1/2},\qquad P=N^\beta,\qquad 9/16<\beta<7/12,
\]
and write
\[
q=ab,\qquad A=N^\theta,\qquad B=N^{1/2-\theta}.
\]
Route205, conditional on its pair-mask extension of Irving Lemma 3.2, has the restored fixed-power exponents
\[
E_1=\beta+\frac14+\frac\theta2,
\qquad
E_2=\frac\beta2+\frac34-\frac\theta4.
\tag{1}
\]
Put
\[
\lambda:=2\beta-1,
\qquad
\nu:=\frac32-2\beta.
\tag{2}
\]
Then the exact savings are
\[
1-E_2=\frac{\theta-\lambda}{4},
\qquad
1-E_1=\frac{\nu-\theta}{2}.
\tag{3}
\]
Consequently
\[
\boxed{E_2(\theta=\lambda)=1,\qquad E_1(\theta=\nu)=1.}
\tag{4}
\]
These equality lines are genuinely critical. They are **not** theorem points obtainable by continuity from the strict fixed-power region.

The Route125 logarithmic lift matters decisively at this resolution. On a fixed macroscopic Type-III cell its coefficient contains
\[
\frac{\log b\,\log f}{\log(mf)}\asymp \log N.
\tag{5}
\]
Thus, even before any other dyadic/divisor losses, a reciprocal estimate of size `N L^{-sigma}` with `L=log N` becomes `N L^{1-sigma}` in the lifted packet. Since the closure target is `o(N/L)`, one needs
\[
\boxed{\sigma>2}
\tag{6}
\]
(up to the usual little-oh refinement at equality). In words: **one logarithm is spent by the Route125 lift and a second logarithm is required by the target itself.**

Irving's printed Lemma 3.2 supplies no such negative logarithm. Its exact source form is
\[
\sum_{r\sim R}|W_C(r)|
\ll_\varepsilon
\left(1+\frac{|C|}{LMR}\right)^{1/2}
\left(RLM^{1/2}+R^{1/2}L^{5/4}M^{3/2}\right)
(|C|R)^\varepsilon.
\tag{7}
\]
The factor `(|C|R)^epsilon` is a **loss**, not a logarithmic saving. Therefore the printed theorem by itself gives neither equality line nor any exponent collar whose distance from the line tends to zero.

The exact collar audit is:

- **equality lines:** not closed;
- **polylogarithmic/logarithmic collar:** not closed by the printed theorem;
- **smooth dyadic averaging:** no gain; the boundary dyadic cell dominates a geometric collar sum;
- **giant-prime density:** at most one universal `1/log N` factor on the `q=pr` complement, insufficient against (5)--(6);
- **shallow signed Möbius/Mertens:** not applicable to the off-zero reciprocal phase without a new theorem;
- **proof-level coarse subpower shoulder:** conditional on the Route205 pair-mask application, yes, after reopening Irving's proof and replacing its `N^epsilon` shorthand by explicit divisor-function losses.

More precisely, let
\[
\theta=\lambda+\delta_-\quad(\delta_->0)
\]
near the lower line and
\[
\theta=\nu-\delta_+\quad(\delta_+>0)
\]
near the upper line. Then the unlifted Irving savings are exactly
\[
N^{-\delta_-/4},
\qquad
N^{-\delta_+/2}.
\tag{8}
\]
If
\[
Z_-:=N^{\delta_-},\qquad Z_+:=N^{\delta_+},
\]
these are `Z_-^{-1/4}` and `Z_+^{-1/2}`.

If one **counterfactually** had only polylogarithmic auxiliary losses and no Irving `N^epsilon` loss, then the intrinsic Route125 budget would require
\[
\boxed{Z_-\gg L^{8+o(1)},\qquad Z_+\gg L^{4+o(1)}}
\tag{9}
\]
for a generic collar. Even granting one full giant-prime density factor `L^{-1}`, the thresholds only improve to
\[
\boxed{Z_-\gg L^{4+o(1)},\qquad Z_+\gg L^{2+o(1)}}.
\tag{10}
\]
At equality `Z_-=Z_+=1`, so even this optimistic prime-density credit is still short by one logarithm.

However, the actual primary proof of Irving Lemma 3.2 allows its `epsilon` bookkeeping to be made explicit at the weaker subpower scale. Every occurrence responsible for `(aQ)^epsilon` is a standard fixed-order divisor/factorization loss (together with `n/phi(n)`, which is smaller). Hence for variables polynomially bounded in `N`, one may replace the source shorthand by
\[
\mathfrak D(N)
=\exp\!\left(C_*\frac{\log N}{\log\log N}
+O(\log\log N)\right)
\tag{11}
\]
for some fixed constant `C_*>0` depending on the finite Route205 decomposition/pair-mask bookkeeping. The grouped Type-III divisor/log coefficient is of the same explicit class and can be absorbed by increasing `C_*`.

Therefore, **conditional on the Route205 pair-mask reduction itself**, the lower collar is deleted whenever
\[
\boxed{
\frac{\delta_-}{4}\log N
-C_*\frac{\log N}{\log\log N}
-2\log\log N\longrightarrow+\infty,
}
\tag{12}
\]
and the upper collar whenever
\[
\boxed{
\frac{\delta_+}{2}\log N
-C_*\frac{\log N}{\log\log N}
-2\log\log N\longrightarrow+\infty.
}
\tag{13}
\]
In particular any shoulder satisfying
\[
\delta_-\log\log N\to\infty
\quad\text{or}\quad
\delta_+\log\log N\to\infty
\tag{14}
\]
is safely inside the proof-level deletion range. With a fixed explicit `C_*`, it suffices respectively that
\[
\delta_->\frac{4C_*+\eta}{\log\log N},
\qquad
\delta_+>\frac{2C_*+\eta}{\log\log N}
\tag{15}
\]
for any fixed `eta>0` and sufficiently large `N`.

This is a genuine `N^{o(1)}` extension toward the boundary, but it is **far thicker** than a logarithmic collar: a polylogarithmic gap has
\[
\delta\asymp\frac{\log\log N}{\log N},
\]
which is much smaller than `1/loglog N`. Thus (12)--(15) do not rescue either equality line or the logarithmic collar requested in the hostile audit.

## 1. Exact boundary algebra

Route205 uses Irving Lemma 3.2 in the reciprocity orientation
\[
L=A=N^\theta,\qquad M=B=N^{1/2-\theta},\qquad R=P=N^\beta.
\]
The two theorem terms are
\[
PAB^{1/2}=N^{E_1},
\qquad
P^{1/2}A^{5/4}B^{3/2}=N^{E_2}.
\]
Substituting (2),
\[
E_2(\lambda)
=\frac\beta2+\frac34-\frac{2\beta-1}{4}=1,
\]
and
\[
E_1(\nu)
=\beta+\frac14+\frac{3/2-2\beta}{2}=1.
\]
The opposite terms remain fixed-power smaller:
\[
E_1(\lambda)=2\beta-\frac14<1,
\]
\[
E_2(\nu)=\beta+\frac38<1
\]
throughout `9/16<beta<7/12`. Hence there is exactly one critical Irving term at each line; there is no hidden second equality that could average against it.

For collar distances,
\[
E_2(\lambda+\delta_-)=1-\frac{\delta_-}{4},
\]
\[
E_1(\nu-\delta_+)=1-\frac{\delta_+}{2},
\]
which proves (8).

## 2. Route125 lift: exact intrinsic log tax

The Route125 smooth lifted packet has the coefficient
\[
\mu(a)(\mu*\mu)(m)
\frac{\log b\log f}{\log(mf)}.
\]
On the macroscopic Route200/205 Type-III cells all three logarithms in the quotient are fixed positive proportions of `L=log N`, so
\[
cL\le
\left|\frac{\log b\log f}{\log(mf)}\right|
\le CL
\tag{16}
\]
for cell-dependent fixed constants `c,C>0`.

Thus this lift is not an innocuous `1+o(1)` factor at the equality line. It is a full positive logarithm. The material-frequency count does not repair it: Route205 correctly notes that the number of material frequencies cancels the existing Route125 Poisson `H^{-1}` normalization. That restoration is scale-neutral; it is not a negative logarithmic average.

For one fixed smooth dyadic collar cell, ignoring all other polylogs, an unlifted bound
\[
N Z^{-c}
\]
becomes
\[
NL Z^{-c}.
\]
To be `o(N/L)` one therefore needs
\[
Z^c/L^2\to\infty.
\]
Putting `c=1/4` and `1/2` gives (9).

Any additional Type-III decomposition, tensor separation, or dyadic family loss only raises the required powers of `L`; it never lowers them.

## 3. Why the printed Irving lemma has no logarithmic reserve

Primary source: A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2, Lemma 3.2 and proof, cached text SHA-256

`2a11e879ce470b9119a0cd1a50ce0c65e758f7d09853d261287d2139c3d10100`.

The source states (7) for arbitrary coefficients bounded by one. The proof's loss comes from:

1. the short Kloosterman estimate Lemma 2.1, where `q^epsilon` is inserted using standard divisor and `phi` estimates;
2. the estimate
   \[
   \sum_{h\le H}(h,n)\ll H\tau(n),
   \]
   followed by a divisor bound;
3. removing support coprime to the numerator by factorizations `a=uvc`, whose number is divisor-bounded.

None is a source of a negative logarithmic power. In particular one may **not** set `epsilon=epsilon(N)` in (7): the implied constant is not uniform in such a choice. Therefore a saving `N^{-delta(N)/4}` or `N^{-delta(N)/2}` with `delta(N)->0` cannot be compared against the printed `N^epsilon` by choosing `epsilon<delta(N)`.

This is the first exact reason that a fixed-power theorem point cannot be silently promoted to its equality/subpower collar.

## 4. Explicitizing the epsilon loss

For the narrower purpose of determining whether *some* subpower shoulder is accessible, reopen the proof rather than the printed theorem statement.

For every fixed-order divisor function,
\[
\tau_k(n)
\le
\exp\!\left(O_k\!\left(\frac{\log(3n)}{\log\log(3n)}\right)\right),
\tag{17}
\]
and
\[
\frac n{\phi(n)}\ll\log\log(3n).
\tag{18}
\]
The number of factorizations `a=uvc` is `tau_3(a)` and obeys the same type of bound. Since every Route205 variable and material numerator is `N^{O(1)}`, replacing each `x^epsilon` invocation in the finite proof gives a total factor of the form (11). The pointwise grouped Type-III coefficient is fixed-order divisor/log bounded and is absorbed into the same `C_*`.

This proves the conditional shoulder criteria (12)--(15). It does **not** produce a numerical sharp value of `C_*`; Irving's paper intentionally suppresses those fixed divisor constants. A numerical `C_*` would require rewriting all standard divisor estimates with explicit constants, which is unnecessary for the qualitative separation
\[
\frac1{\log\log N}
\gg
\frac{\log\log N}{\log N}.
\]

Hence the proof-level conclusion is robust: there is room for an `N^{o(1)}` shoulder, but not down to a polylogarithmic distance from the line.

## 5. Prime density does not close equality

Route205's exact nonfactorable complement has
\[
q=pr,
\qquad p\text{ prime},
\qquad p\asymp N^{\nu+o(1)},
\qquad r\lesssim N^{\lambda+o(1)}.
\tag{19}
\]
At the exact transition anatomy the giant prime is unique. Since it is unweighted as a factor of the physical squarefree modulus, its cardinality is smaller than an unrestricted integer family by one factor of order `1/L`.

Grant the most optimistic possible bookkeeping: suppose a prime-sensitive re-proof of the relevant Irving term preserves the **full** `L^{-1}` density. This is already stronger than what printed Lemma 3.2 states. Then the Route125 lift `x L` cancels that density, returning an `N`-scale bound at equality. The target remains `N/L`. Thus the equality core is still short by one full logarithm.

There is only one universally forced prime in (19). The residual `r` is not universally prime, so no second density factor exists for the complete family. A semiprime sub-subfamily may carry another density, but deleting that sub-subfamily does not delete the equality line.

This proves the prime-density negative verdict without needing a delicate sparse refinement of Irving.

## 6. Smooth dyadic averaging gives no boundary gain

Suppose the lower collar is divided multiplicatively into cells with
\[
Z_-=2^j.
\]
The power part of (8) gives
\[
2^{-j/4}.
\]
Summing over a collar,
\[
\sum_{j\ge j_0}2^{-j/4}\asymp 2^{-j_0/4}.
\]
The first cell controls the whole sum. The same holds at the upper line with `2^{-j/2}`.

A smooth partition of unity merely replaces the sharp dyadic cells by bounded-overlap cells with the same geometric behavior. It cannot create a measure factor from the fact that the equality line has zero width in exponent space: the physical integer family in the boundary cell has full arithmetic mass.

Likewise the smooth Poisson material-frequency weights have total restored `L^1` mass `O(1)` after the Route125 `H^{-1}` prefactor. They supply no negative logarithmic factor.

## 7. Why shallow Möbius cancellation is not source-legal here

On the giant-prime/tiny-residual anatomy, after Route205 reciprocity the residual sign appears schematically in a sum of the form
\[
\sum_r \mu(r)\,F(r)\,
 e_n(-K\overline{rp}),
\tag{20}
\]
with varying composite modulus `n\asymp P=N^beta` and nonzero material numerator `K=Nh`.

Classical Mertens cancellation controls
\[
\sum_{r\le x}\mu(r)
\]
and, by Abel summation, smooth functions of the *ordinary real variable* `r`. It does not control the discontinuous modular-inverse phase in (20). The map `r -> inverse(r) mod n` has no bounded-variation real derivative to which ordinary Abel/Mertens can be attached.

Applying Cauchy to reach Irving's existing estimates squares this `mu(r)` sign away. Keeping it before Cauchy is precisely a signed reciprocal theorem of the type isolated as open in Route198. Therefore no existing shallow signed-Möbius estimate closes the equality collar.

The zero/principal mode is not being reclassified here: Route205 is an off-zero Type-III attachment and inherits the already separate Route125/135 zero-mode bookkeeping. G488 does not delete a principal term sectorwise.

## 8. Exact budget table

Let `D(N)` denote all non-power analytic losses before the Route125 lift.

| location | Irving power gain | full lifted scale | requirement for `o(N/L)` |
|---|---:|---:|---:|
| lower equality `theta=lambda` | `1` | `N L D(N)` | impossible unless `D(N)=o(L^-2)` |
| upper equality `theta=nu` | `1` | `N L D(N)` | same |
| lower collar `Z_-=N^(theta-lambda)` | `Z_-^-1/4` | `N L D(N) Z_-^-1/4` | `Z_-^(1/4) >> L^2 D(N)` |
| upper collar `Z_+=N^(nu-theta)` | `Z_+^-1/2` | `N L D(N) Z_+^-1/2` | `Z_+^(1/2) >> L^2 D(N)` |
| equality + one optimistic prime density | `L^-1` | `N D(N)` | still need `D(N)=o(L^-1)` |

For the printed Irving statement, `D(N)=N^epsilon` for every fixed requested `epsilon>0`; no `N^o(1)` collar follows from it. For the proof-level explicitization,
\[
D(N)\le\exp(C_*L/\log L+O(\log L)),
\]
which gives (12)--(15).

## 9. Status and parent-facing consequence

Classification:

- equality algebra (4), collar slopes (8): **proved_lemma / exact algebra**;
- Route125 intrinsic `+log N` tax (16): **proved on fixed macroscopic cells**;
- "printed Irving gives no logarithmic collar": **proved source-interface statement**;
- prime-density insufficiency at equality: **proved even under an optimistic full `1/log N` credit**;
- smooth dyadic averaging insufficiency: **proved geometric-series argument**;
- shallow ordinary Mertens insufficiency: **proved interface mismatch; a new reciprocal Möbius theorem would be required**;
- proof-level `delta >> 1/loglog N` shoulder: **conditional on the Route205 pair-mask/application architecture**, obtained by reopening Irving's proof and explicitizing fixed-order divisor losses;
- any logarithmic/polylog collar, either equality line, or all of Route205 complement: **OPEN**;
- Goldbach conjecture: **OPEN**.

The parent should therefore keep both equality lines and a genuinely thin transition region alive. Route205 may safely be sharpened from "fixed positive margin only" to a proof-level statement that reaches exponent distances larger than a sufficiently large constant times `1/loglog N`, conditional on its pending hostile certification. It should **not** be sharpened to polylogarithmic distance, and neither equality line should be promoted.

## Source ledger

- `synthesis/PARENT_ROUTE_205_factorable_modulus_Irving_candidate.md`  
  SHA-256 `633d37c5a1716cc27c5160a4d0b4678296c8f6795d3860d4444871e74c8207fd`.
- `outputs/G471/RESULT.md`  
  SHA-256 `f67830dc522b3d3fbe577ca1b7564736d69650920cb0d5f1a821ee81117725bc`.
- `synthesis/PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`  
  SHA-256 `353b9bb5db297026a632df367fc4c7d6c4829ac9a7f8602ca799938e681ba085`.
- A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2, cached primary text `outputs/G483/sources/irving1301.6372.txt`, Lemma 3.2 and pp.5--9 proof  
  SHA-256 `2a11e879ce470b9119a0cd1a50ce0c65e758f7d09853d261287d2139c3d10100`.
- matching cached PDF SHA-256 `e33ce581863d13081bde2f7da03b3e798c237dca9c553c7710b917c96f8eb810`.

Finite exact budget checker: `outputs/G488/collar_budget_check.py`.

## Bottom line

The Route205 equalities
\[
\boxed{\theta=2\beta-1},
\qquad
\boxed{\theta=\frac32-2\beta}
\]
remain genuine live boundaries. Neither prime density, the printed Irving estimate, smooth dyadic averaging, nor ordinary shallow Möbius cancellation supplies the two logarithms required after the Route125 lift.

There is a narrower positive statement: once Irving's hidden divisor losses are made explicit, the strict theorem extends through a **coarse subpower shoulder** whose exponent-distance from the boundary is `>>1/loglog N` (or larger than an explicit sufficiently large constant multiple thereof). This does not reach polynomial-log distance and does not include equality.

**Goldbach remains OPEN.**
