# G556 RESULT — blind hostile duplicate of the prescribed-macroscopic-J U1 transition component

Date: 2026-08-31
Durable child: `goldbach-g556-260831`
Logical session: `s_23488cd0d8e554a02855474f`

## Verdict

**PASS / independent blind duplicate of G550's prescribed-macroscopic-`J` transition component. Goldbach remains OPEN.**

Before opening G550 or Route239/240, G556 independently derived and froze a read-only provisional result with SHA-256

`f3e2288afb812843fdd2069110534ab61faa1583f0f86c16abfeb538185587ab`.

The blind result proves the following component theorem from hostile-certified Route228 plus G527/G528 and the primary Irving/Fouvry--Shparlinski proof interface.

Fix a compact strict beta-cell
\[
K_\beta\Subset(9/16,7/12),
\qquad L=\log N,
\qquad \lambda=2\beta-1.
\]
On the Route228 residual-free U1 transition nonzero-frequency packet write
\[
q=pr,
\qquad
p\asymp G=N^{3/2-2\beta}Z^{-1}\text{ prime},
\qquad
r\asymp R=N^\lambda Z,
\]
with bounded-polylog `Z` and fixed adversarial even `N`.

Let `J>=1` be fixed. Restrict `r` to one prescribed **one-count** component
\[
\boxed{r=t_1\cdots t_J}
\]
where every `t_i` is prime in a prescribed dyadic/macroscopic fixed-positive-power window
\[
t_i\asymp X_i=N^{\sigma_i}z_i,
\qquad
\sigma_i\ge\sigma_*>0,
\qquad
\prod_iX_i\asymp R,
\]
and the polylogarithmic factors `z_i` remain in the prescribed `Z` shell.

If `C_0` denotes the **same fixed finite full-restoration logarithmic exponent** whose existence is hostile-certified by G527/G528/Route228, then
\[
\boxed{
\mathcal T_J(Z)
\ll_{K_\beta,J,\boldsymbol\sigma}
N Z^{-1/4}L^{C_0-J}
+N^{1-c_\beta}.
}
\tag{G556.1}
\]

Thus each prescribed macroscopic cofactor prime contributes one full negative logarithm in the proof ledger. No numerical minimal `J` is certified, because the project has not frozen a numerical value of `C_0`.

After blind freeze, G550 and Routes239/240 were opened. They agree with G556 on the exact `L^{-J}` mechanism, the final bound (G556.1), the one-count/component guardrail, and the prohibition on assigning a small numerical `J`. G556 therefore discharges the independent blind-replay gate for this **structured component only**.

---

## 1. Starting transition geometry

Route228/G527/G528 give, on every compact strict beta substrip,
\[
\lambda=2\beta-1,
\qquad
\nu=\frac32-2\beta=\frac12-\lambda,
\]
and the transition anatomy
\[
q=pr,
\qquad
p\asymp G=N^\nu Z^{-1}\text{ a unique actual prime},
\qquad
r\asymp R=N^\lambda Z.
\]
The Route205/Irving orientation is
\[
Q_{\rm Irving}=P=N^\beta,
\qquad L_{\rm Irving}=R,
\qquad M_{\rm Irving}=G.
\]
The two restored power branches are
\[
PRG^{1/2}=N^{2\beta-1/4}Z^{1/2},
\tag{1.1}
\]
\[
\boxed{P^{1/2}R^{5/4}G^{3/2}=NZ^{-1/4}.}
\tag{1.2}
\]
The first branch retains a fixed positive power margin throughout every compact strict beta-cell; the second is the unique logarithmically critical transition branch.

Exact rational checks at `beta=9/16,23/40,7/12` give critical N-exponent exactly `1`, first-branch exponents `7/8,9/10,11/12`, and critical Z-exponent exactly `-1/4`.

---

## 2. One-count J-prime support has density `L^{-J}`

For the prescribed prime slots,
\[
\#\{t_i\asymp X_i:t_i\text{ prime}\}
\ll \frac{X_i}{\log X_i}
\ll_{K_\beta,J}\frac{X_i}{L},
\tag{2.1}
\]
because `sigma_i>=sigma_*>0` is a fixed positive power and a bounded-polylog displacement changes `log X_i` only by `O(log L)`.

The analytic variable is the physical integer `r`, not an expanded ordered tuple. Let `\mathcal R_J(Z)` be the deterministic one-count set of physical residuals admitted by the prescribed windows. Then
\[
\boxed{
\#\mathcal R_J(Z)
\ll_{J,\boldsymbol\sigma}
\frac{R}{L^J}.
}
\tag{2.2}
\]

If windows overlap, a canonical ordering/tie-breaker assigns each physical `r` once. Counting all ordered prime tuples is used only as an **upper bound** for (2.2); those tuples are not reintroduced into the theorem-facing sum. Any permutation multiplicity is bounded by `J!`, a fixed constant.

This is the exact sense in which there is **no free factor-count logarithm and no double counting**.

---

## 3. Why the proof gains the full `L^{-J}`, not `L^{-J/2}`

The decisive primary-source point is the first line of Irving Lemma 3.2's proof. In its temporary numerator-coprime form, after fixing the first reciprocal variable `l`, Irving begins with an outer triangle inequality of the form
\[
\sum_{n\sim P}|W_{A,n}|
\le
\sum_l W_1(l).
\tag{3.1}
\]
Under the hostile-certified Route205 orientation,
\[
l=r,
\qquad m=p,
\qquad q_{\rm Irving}=n.
\]
Cauchy is applied only **inside** `W_1(r)`, after the opening sum (3.1). Therefore the proof is linear in the residual support at the exact point where the physical `mu(r)` sign is discarded.

Replacing a full dyadic `r~R` family by the one-count set `\mathcal R_J` multiplies the entire reopened proof by
\[
\frac{\#\mathcal R_J}{R}
\ll L^{-J}.
\tag{3.2}
\]
There is no square root of this density loss because there is no preceding Cauchy over `r`.

For the unique giant-prime variable `p~G`, G527/G528 already reopen the off-diagonal square-root branch and keep the prime-pair cardinality. Its known factor is
\[
\#\{p\sim G:p\text{ prime}\}\ll G/\log G,
\]
which yields the baseline `1/log G` after Irving's internal square-root operation.

Thus the critical pre-restoration skeleton on the J-prime component is
\[
\begin{aligned}
\mathcal S_{J,\rm crit}
&\ll
L^{C_*}
P^{1/2}R^{1/4}G^{1/2}
\#\mathcal R_J
\#\{p\sim G:p\text{ prime}\}\\
&\ll
L^{C_*-J-1}
P^{1/2}R^{5/4}G^{3/2}.
\end{aligned}
\tag{3.3}
\]
The first Irving branch likewise gains `L^{-J}` and remains fixed-power small.

G528's final `C_0` is defined only after the giant-prime `1/log G` has been combined with the positive Route125 lift and all fixed source/divisor/smooth/material costs. The J-prime restriction introduces no new family expansion. Hence the **same baseline `C_0`** becomes
\[
C_0\longmapsto C_0-J,
\]
which proves (G556.1).

The word “exactly” here refers to the proof-level logarithmic exponent: the restricted proof gains one full `L^{-1}` per prescribed macroscopic prime slot. No asymptotic lower bound for the component cardinality is claimed.

---

## 4. Numerator-gcd audit: no selected prime logarithm is lost

Let `A=Nh!=0` be one fixed material numerator. Since `|A|=N^{O(1)}` and all relevant prime variables have fixed positive-power size, the nonprimitive layers separate cleanly.

### 4.1 Giant prime divides the numerator

If the unique giant prime `p~G` divides `A`, then
\[
\#\{p\sim G:p\mid A\}
\le \frac{\log|A|}{\log G}=O_{K_\beta}(1).
\]
As in G528, this branch is fixed-power smaller and does not participate in the logarithmic critical term.

### 4.2 A prescribed cofactor prime divides the numerator

Suppose some selected `t_i` divides `A`. Since
\[
t_i=N^{\sigma_i+o(1)},
\qquad \sigma_i\ge\sigma_*>0,
\]
there are only
\[
O_{K_\beta,J}(1)
\]
possible primes from that slot dividing `A`. The main unrestricted slot has cardinality `\asymp X_i/L` at power scale, so pinning one slot to the numerator gives a fixed positive power saving.

Equivalently, in Irving's exact final support-removal decomposition, any nontrivial
\[
u=(r,A)
\]
contains at least one macroscopic selected prime. On the critical branch the transformed term carries the inherited factor
\[
u^{-5/4},
\]
which is already fixed-power small.

Therefore every numerator-gcd state that destroys even one of the `J` prime-density slots is absorbed into the `N^{1-c_\beta}` remainder. The only logarithmically critical numerator layer has
\[
(rp,A)=1
\]
and retains all `J` factors of `L^{-1}`.

This is pointwise in the adversarial target/numerator; no target average is used.

---

## 5. Divisor, smooth, material, and sign restoration

The J-prime restriction does not spend back any of the new negative logarithms.

1. **Residual divisor factors.** On the component, `r` is squarefree with exactly J prime factors, so
   \[
   \tau(r)=2^J,
   \]
   a fixed constant. The generic divisor moments used by G528 only improve.
2. **Arbitrary bounded pair mask.** The hostile-certified proof-level extension of Irving Lemma 3.2 accepts the physical one-count `r,p` mask directly. The prime slots never need to be tensor-separated inside the exponential sum.
3. **Grouped Vaughan modulus coefficient.** The coefficient on `n~P` uses exactly the same fixed `L^2` moment as G528. Restricting `r` cannot enlarge it.
4. **Archimedean reciprocity factor.** It depends on the physical product `r`, `p`, `n` and has the same fixed-polylog bounded variation. No derivative is taken with respect to a prime-factor representation of `r`.
5. **Material-frequency family.** The frequency mass restores against the same Route125 Poisson normalization. The J-prime support creates no new frequency sum.
6. **Zero/principal layer.** The zero mode remains globally handled by the inherited Route135/216 machinery. G556 makes no sectorwise zero-mode claim.
7. **Prime powers/nonunits/exceptional numerator primes.** These remain fixed-power smaller in the inherited source normalization.
8. **Physical signs.** The exact inherited `mu/kappa` weights remain inside the one-count bounded mask. G556 claims no cancellation from them. On an exactly `(J+1)`-prime squarefree physical modulus the Möbius sign is fixed, but this sign is not credited as analytic saving.

Thus the full relative improvement is genuinely `L^{-J}` through the complete hostile-certified restoration ledger.

---

## 6. Exact target condition and the no-numeric-J guardrail

Dividing (G556.1) by the parent target `N/L` gives
\[
\frac{N Z^{-1/4}L^{C_0-J}}{N/L}
=Z^{-1/4}L^{C_0-J+1}.
\]
Therefore the restricted component is `o(N/L)` whenever
\[
\boxed{
Z^{1/4}L^{J-C_0-1}\to\infty.
}
\tag{6.1}
\]

At exact transition equality `Z=1`, a formal sufficient condition is
\[
\boxed{J>C_0+1.}
\tag{6.2}
\]
If one asks for the stronger explicit successor size
\[
NZ^{-1/4}L^{-1-\eta},
\]
then it is enough that
\[
\boxed{J>C_0+1+\eta.}
\tag{6.3}
\]

G528/Route228 certify only that `C_0` is one finite fixed exponent. Several localizer/divisor/smooth exponents remain symbolic by project convention. Hence G556 **does not assign any numerical minimum J**, and in particular does not infer that `J=1`, `2`, or any other small integer closes equality.

This is exactly the Wave22 manifest guardrail and agrees with Route239/240 after unblinding.

---

## 7. Why this is genuinely component-level

Nothing in the Route228 transition anatomy forces the arbitrary cofactor `r` to have the prescribed J-prime factorization. The unrestricted bounded-polylog nucleus may contain:

- prime `r`;
- prime times subpower/polylog factors;
- balanced or unbalanced squarefree composites;
- many-small-prime residuals;
- factor counts or factor scales not matching the prescribed windows.

The proof of (2.2) uses prescribed windows. If one releases those windows and sums over all possible prime-factor scales, logarithmic integrals/factor-count multiplicities must be paid; one may not simply retain one `L^{-1}` per abstract prime factor. In particular, fixed `Omega(r)=J` without prescribed macroscopic scales is **not** the theorem proved here.

Therefore (G556.1) is a true support-density theorem for one structural subfamily, not a covering theorem for the complete transition nucleus.

---

## 8. Blind comparison with G550 and Routes239/240

The blind provisional was frozen before any comparison. Post-freeze comparison found substantive agreement on every assigned item.

| Item | Blind G556 | G550 / Route239/240 | Final verdict |
|---|---|---|---|
| first loss of residual structure at Irving opening triangle | independently source-derived | same | **PASS** |
| one-count J-prime support count | `#R_J << R L^-J` | same | **PASS** |
| full rather than square-root density gain | `L^-J` | same | **PASS** |
| critical power | `N Z^-1/4` | same | **PASS** |
| full restored component bound | `N Z^-1/4 L^(C0-J)+N^(1-c_beta)` | same | **PASS** |
| numerator-gcd layers | selected-prime gcd states fixed-power small; main branch retains all logs | G550 says no worse under inherited G527/G528 audit | **compatible / PASS** |
| factor-count restoration | none; one-count physical r; tuple count only upper-bounds support | same component discipline | **PASS** |
| numeric minimal J | explicitly not claimed | explicitly forbidden without log audit | **PASS** |
| whole bounded-polylog nucleus | explicitly not claimed | remains open | **PASS** |
| Goldbach | OPEN | OPEN | **PASS** |

The only presentational difference is the target strength: the blind provisional used `J>C_0+1` for little-oh relative to `N/L`, while G550 records `J>C_0+1+eta` for the stronger named target `L^{-1-eta}`. These are consistent statements, not a discrepancy.

Accordingly the **blind duplicate gate for G550 Proposition G550.A is discharged**. Parent integration may promote this prescribed-macroscopic-J residual transition component to hostile-certified status, while leaving the numerical-J problem to the separate G557 normalization audit.

---

## 9. Primary/project source ledger

Blind pre-freeze sources and hashes:

- Route228: `131a9cdba2dcfe430593b75e71e825d0fc0a06b8842028d265d90992bd89a1e2`;
- G527 RESULT: `782b1549d5a37c38fe7fd8e9e8c186a3bc43cd4e6a8843bec8f2d9aa3159f0bd`;
- G528 RESULT: `a078c748d909975763d8f56591c95529bc509b263b61acb506e20e97b6d315af`;
- A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, cached text SHA-256 `2a11e879ce470b9119a0cd1a50ce0c65e758f7d09853d261287d2139c3d10100`; primary proof points: Lemma 2.1 and Lemma 3.2, especially opening triangle, internal Cauchy, incomplete Kloosterman step, and numerator-gcd decomposition;
- E. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, cached text SHA-256 `ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`; used for the exact short Kloosterman/Ramanujan square-root factor.

Post-freeze comparison sources:

- G550 RESULT SHA-256 `f30c153f3f415b25da5eae0d28d3d073a5004c6164664f7fb74dc2c80585549e`;
- Route239 SHA-256 `5d48e9b9ceb25998c5d3b66f643799fb53b82e032aa773f21b16cd88cd094ba3`;
- Route240 SHA-256 `9ebdfca4af11ca473f3f73a139d58c92ae0e0b9d83867d90c1db5c9061ceb556`.

`PROVISIONAL.md` remained read-only and rehashed identically after unblinding.

---

## 10. Reusable statement

### Proposition G556.A — hostile-duplicated macroscopic-J residual transition component

Fix `K_beta` compactly inside `(9/16,7/12)`, fixed `J>=1`, and prescribed positive-power prime windows with a deterministic one-count selector whose product scale is `R=N^(2 beta-1) Z`, with bounded-polylog `Z`. On the hostile-certified Route228 residual-free U1 transition off-zero packet, if `C_0` is the fixed fully-restored exponent from G527/G528, then
\[
\mathcal T_J(Z)
\ll
N Z^{-1/4}(\log N)^{C_0-J}
+N^{1-c_\beta}.
\]
The gain `(log N)^(-J)` comes from the linear opening sum over the first Irving reciprocal variable and survives all inherited numerator-gcd, divisor, smooth, material-frequency, and one-count restorations. The statement is component-level and supplies no numerical minimum `J` until `C_0` is explicitly normalized.

Status: **proved component lemma + independent blind duplicate of G550.A; eligible for parent hostile certification.**

## Goldbach

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
