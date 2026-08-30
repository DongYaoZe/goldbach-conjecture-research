# G95 RESULT — Route057 does not splice to complete off-balanced semiprime coverage

Date: 2026-08-29  
Durable child: `goldbach-g95-260829`  
Logical session: `s_5e7599f864cad2d07cb0c3a8`

**Status: [coverage refuted; explicit fixed-power open factor-ratio interval].**

## Executive verdict

The proposed splice is **not proved** by Routes019–037/053–057 plus the hostile audits G50–G58/G61–G65/G70/G89.

Route057 genuinely removes the **polylogarithmically balanced canonical `Omega=3` root core** by an exact low/high composite-sector excision whose positive `S1` price is `o(N/log N)`.  It does **not** remove a fixed-power-width internal factor strip.  G89 proves that summing such boxes restores one logarithm and that a fixed-width substrip can have deletion price `>= cN/log N` for infinitely many even targets, so a universal budget-safe extension of Route057 to that strip is false.

More importantly for the proposed splice, the earlier Maynard/Lichtman/DoubleDivisor/medium-gap routes do **not** cover all of the remaining strip.  A concrete relative-open witness is

\[
\boxed{
\frac{121}{500}<\sigma<\frac{249}{1000},
\qquad 0.242<\sigma<0.249,
}
\tag{I}
\]

where, in the canonical `Omega=3` complement,

\[
m=p_1p_2p_3,
\qquad
p_1=N^{\sigma+o(1)},
\quad p_2=N^{1/2-\sigma+o(1)},
\quad p_3=N^{1/2+o(1)}.
\tag{1}
\]

Thus

\[
\frac{p_2}{p_1}=N^{1/2-2\sigma+o(1)},
\qquad
0.002<\frac12-2\sigma<0.016,
\tag{2}
\]

so this is a genuine **fixed-power imbalance**, not Route057's `log^{O(1)} N` imbalance.

On this interval no listed route gives a theorem-level estimate for the full remaining physical sector.  Even after granting the analytic theorems substantially more flexibility than their literal coefficient hypotheses allow, a robust four-effective-factor / long-`Lambda` stress cell remains outside Lichtman MainProp, Maynard MainProp/SecondProp/Zhang/Triple, both DoubleDivisor interfaces, and Fundamental/Type-I.  Route033 removes only its medium-prime sub-sector; the four-factor all-gap remainder is precisely the G58/G61/G63/G65 endpoint that is still open.

Hence the requested output is the second alternative:

\[
\boxed{\textbf{there is an explicit open off-balanced factor-ratio interval, namely (I).}}
\]

This is a statement about the **current proof architecture and checked theorem interfaces**, not an impossibility theorem for a new dispersion/switching estimate.  Goldbach's conjecture remains open.

---

## 1. Exact Route006 variable dictionary: do not swap the semiprime side silently

Let

\[
m=N-n=dk,
\]

with Route006 notation:

- `d>alpha` is the **high divisor**;
- `k=m/d` is the **complementary divisor / triangular AP modulus**;
- `n=N-dk` carries `Lambda(n)`;
- `alpha=N^{1/2}/(log N)^L`.

In the canonical `Omega=3` cell (1), put

\[
D=p_1p_2,
\qquad P=p_3.
\]

The two mutual-high ordered Route006 terms are

\[
(d,k)=(D,P)
\quad\text{and}\quad
(d,k)=(P,D).
\tag{3}
\]

They must be distinguished:

| ordered term | high divisor `d` | complementary/AP modulus `k` | where the semiprime sits |
|---|---|---|---|
| original canonical orientation | `D=p_1p_2` | `P=p_3` | **high-divisor/coefficient side** |
| reciprocal orientation | `P=p_3` | `D=p_1p_2` | **AP-modulus side** |

Therefore a theorem about semiprime **moduli** can only be inserted directly into the second orientation.  Applying it to the first orientation by merely renaming `d` as `q` is a variable-side error.

Route053's reciprocal identity lawfully combines the two physical terms and gives

\[
\log(P/D)
\]

for the `P2 x P1` parity configuration, but G70/G89 show that the remaining low-complement terms restore the full fixed-`m` derivative and that the centered mean has no pointwise reciprocal partner.  The reciprocal identity is useful structure, not complete semiprime-factor-ratio coverage.

---

## 2. What Route057 really covers

Route057 selects the canonical squarefree `Omega=3` sector with

\[
p_1,p_2=N^{1/4}(\log N)^{O(1)},
\qquad
p_3=N^{1/2}(\log N)^{O(1)},
\]

and both `p_1p_2` and `p_3` above `alpha`.  Equivalently,

\[
\sigma=\frac14+O\!\left(\frac{\log\log N}{\log N}\right).
\tag{4}
\]

The complete selected low/high divisor contribution cancels algebraically, and its positive `S1` price is

\[
\ll \frac{N(\log\log N)^C}{\log^2N}
=o(N/\log N).
\]

That is a genuine proved local excision.

But (I) is separated from (4) by a fixed exponent.  In (I), `p_2/p_1=N^c` with fixed `c>0`, whereas Route057 permits only `p_2/p_1=(log N)^{O(1)}`.  Route057 therefore has **zero overlap** with (I) for sufficiently large `N`.

---

## 3. G89 already blocks the naive full-strip extension

G89 parameterizes the ordered canonical residual-prime strip by

\[
p_1=N^{u+o(1)},
\qquad
p_2=N^{1/2-u+o(1)},
\]

with

\[
g<u<1/4,
\qquad
g=\frac12-\frac3{11.49}=0.238903394\ldots .
\]

Our interval (I) lies strictly inside this strip.

For one fixed factor box, the two-linear-form upper sieve gives a deletion price of order at most `N/log^2 N` up to the singular factor, so a polylogarithmic collection of boxes is safe.  However, integrating a fixed-power-width family of internal semiprime scales produces the nonzero scale measure

\[
\int_{u_0}^{u_1}\frac{du}{u(1/2-u)}>0.
\]

G89 proves two facts relevant here:

1. the natural/upper-sieve scale of a fixed-width substrip is `mathfrak S(N)N/log N`, not `o(N/log N)`;
2. by a PNT averaging construction, any fixed-width substrip strictly inside `(g,1/4)` attains `>=cN/log N` on infinitely many even targets.

Thus Route056's exact composite-sector cancellation remains algebraically available, but its `S1` cost is **not uniformly budget-safe** on (I).  Route057 cannot simply be widened from polylog balance to fixed-power balance.

---

## 4. Hostile theorem-interface stress cell on the reciprocal semiprime-modulus side

To test the claim that prior distribution theorems fill the remaining strip, take the reciprocal ordered term of (3), so the actual AP modulus is

\[
k=D=p_1p_2=N^{1/2+o(1)}.
\]

Let

\[
\sigma=\frac{\log p_1}{\log N},
\qquad
\tau=\frac{\log p_2}{\log N}=\frac12-\sigma,
\qquad \sigma\le\tau.
\]

As a deliberately generous stress test for the prime-side distribution problem, use the stable four-effective-factor geometry already isolated by G58/G61/G63,

\[
(0.18,0.18,0.32,0.32),
\tag{5}
\]

or a sufficiently small relative-open neighborhood of it.  This is **not** an identification of the HB factors with `p_1,p_2`; the factors in (5) live on the prime/HB side, whereas `p_1,p_2` divide the Route006 complement.  They are independent variable families joined only through the progression/congruence.  This distinction is essential.

The use of (5) is conservative: below I often grant every original-factor subproduct as though it were a legal theorem coefficient, even when the literal source has roughness or Siegel--Walfisz restrictions.  If the exponent inequalities already fail under that over-generous model, the actual theorem certainly cannot be invoked by that slot assignment.

---

## 5. Lichtman MainProp: exact exhaustive slot audit leaves (I) uncovered

The primary source `primesAPGold2.tex`, Proposition `MainProp`, with Goldbach residue size `rho=1` and Kim--Sarnak `theta=7/32`, gives at zero source slack

\[
u_1<\nu,
\tag{L1}
\]
\[
2\nu+u_2+2u_3<1,
\tag{L2}
\]
\[
\frac7{32}+\nu+u_1+5u_2+2u_3<2,
\tag{L3}
\]
\[
2\frac7{32}(\nu+u_3-u_2)+\nu+u_1+5u_2+2u_3<2.
\tag{L4}
\]

For the semiprime modulus `p_1p_2`, every literal direct assignment has each `Q_i` equal to `1`, `p_1`, `p_2`, or `p_1p_2`.  I exhaustively checked all bundled and separated assignments.  For the only relevant proper subproduct exponents of (5), the exact zero-slack feasible `sigma` intervals are:

| prime-side subproduct exponent `nu` | all direct semiprime MainProp feasibility |
|---:|---|
| `9/50 = 0.18` | **none** |
| `8/25 = 0.32` | only `9/50 < sigma < 769/3200 = 0.2403125` |
| `9/25 = 0.36` | only `7/50 < sigma < 737/3200 = 0.2303125` |

The best `nu=0.32` assignment is the larger modulus prime in `Q1` and the smaller in `Q2`; its spectral inequality becomes equality at exactly `sigma=769/3200`.

Since

\[
\frac{121}{500}=0.242>\frac{769}{3200}=0.2403125,
\]

**no direct Lichtman MainProp slot assignment is feasible anywhere on (I)** even after discarding every positive source `epsilon`.  Restoring the literal `x^{-epsilon}`, `x^{-8epsilon}`, and `x^{-15epsilon}` margins only shrinks the feasible intervals.

This directly answers the task's warning about existential slot feasibility: a statement that “some regrouping might fit MainProp” is not enough; on (I), all direct slot supports have been exhausted and none fit this stress cell.

---

## 6. Maynard MainProp / SecondProp / Zhang / ExtendedTypeII also fail on (I)

The literal Maynard primary source `Uniform.tex` was checked.

### MainProp

At root scale `QR=N^{1/2+o(1)}` and `delta=0`, Maynard MainProp requires, up to log slack,

\[
R\le N^{1/10}.
\]

But both indivisible semiprime factors on (I) have exponents `>0.242`.  Separating them therefore violates the small-`R` condition by a fixed power.  Bundling both factors into one modulus slot leaves the other slot trivial and does not satisfy the literal nontrivial range/N-window needed at the root endpoint.

### SecondProp / ExtendedTypeII

Maynard's SecondProp requires a genuine `Q3` on approximately the `N^{1/10}` scale after the other slot constraints are imposed.  ExtendedTypeII is even more explicit: at zero slack it requires

\[
Q_2<N^{1/16},
\]

and with `Q2=1` the strict `Q3` interval collapses at `N^{1/10}`.  An indivisible modulus prime of exponent `>0.242` cannot occupy either small slot; the unit/bundled degeneracies do not open a legal interval.  This is the same source-level obstruction G63 found at exact balance, with a large fixed margin on (I).

### Zhang

For separated factors, the Zhang condition

\[
Q_1^7Q_2^{12}<N^{4-o(1)}
\]

has exponent, depending on orientation,

\[
7\tau+12\sigma=\frac72+5\sigma,
\qquad
7\sigma+12\tau=6-5\sigma.
\]

On (I), these ranges are respectively

\[
4.71<\frac72+5\sigma<4.745,
\]

and

\[
4.755<6-5\sigma<4.79,
\]

both a fixed distance above `4`.  Bundling the whole root semiprime into `Q1` makes the Zhang `N`-window demand simultaneously `N_var>N^{1/2+epsilon}` and `N_var<N^{1/2-epsilon}`; bundling into `Q2` already violates the `Q_1^7Q_2^{12}` condition.

So none of Maynard's adjacent Type-II/Zhang interfaces covers (I).

---

## 7. Triple: best off-balanced orientation still leaves the F4 residual too long

Maynard `Triple` permits an arbitrary divisor-bounded residual `M` and three smooth displayed variables, with

\[
M<\min(R,Q^{1/2})
\]

at exact root scale, apart from mandatory logarithmic shrinkage.

For the four-factor cell (5), the best possible residual is a single `N^{0.18}` factor.  With modulus factor exponents `sigma` and `tau=1/2-sigma`, optimize over both orientations:

\[
C_{\rm Triple}(\sigma)
=
\max\{\min(\sigma,\tau/2),\min(\tau,\sigma/2)\}.
\]

For `sigma>1/6` and `sigma<1/4`, this simplifies to

\[
C_{\rm Triple}(\sigma)=\frac14-\frac\sigma2.
\]

Hence on (I)

\[
0.1255<C_{\rm Triple}(\sigma)<0.129,
\]

whereas the residual exponent is `0.18`.  Triple therefore fails by at least about `0.051` in exponent before its negative logarithmic margin is restored.

This is a genuine fixed-power failure, not an endpoint equality.

---

## 8. Both DoubleDivisor interfaces fail the four-factor all-gap witness

Maynard's individual `DoubleDivisor` theorem is uniform for two interval variables up to modulus

\[
q\le X^{2/3-\epsilon},
\]

where `X` is the product scale of those two displayed variables.

For (5), the most favorable use exposes the two `0.32` variables and leaves the two `0.18` variables outside, with residual exponent

\[
\mu=0.36,
\qquad X=N^{1-\mu}=N^{0.64}.
\]

The resulting modulus ceiling is only

\[
N^{(2/3)0.64}=N^{0.426\overline6},
\]

strictly below the required root modulus `N^{1/2}`.  Every other choice leaves a longer residual and is worse.

Lichtman's `DoubleDivisor` has the same `Q<=(x/M)^{2/3-3epsilon}` geometry and additionally requires the two displayed variables to be sufficiently long and rough.  It therefore cannot rescue this cell either.

G61 correctly uses Maynard's individual theorem to remove unrestricted **two-effective-variable** cells at high HB order; that result must not be promoted to a four-unweighted-factor theorem.

---

## 9. Fundamental/Type-I and the medium-gap routes are only partial

### Fundamental / Type-I

No individual factor in (5) has exponent near `1/2`; the largest is `0.32`.  Lichtman's Fundamental lemma requires one actual rough unweighted variable long enough relative to the modulus.  Grouping several HB factors into a product does not turn that product into the literal unweighted rough variable of the theorem.  There is no Type-I deletion of the full F4 cell.

### Route033 / Route037

Route033's weighted Bettin--Chandee lemma is a genuine theorem for a **localized extracted short-prime variable** (subject to its near-balanced semiprime support).  It does not estimate the tuples in which every one of the four effective prime-side factors lies in the simultaneous medium-prime gap.

For `r=4` effective factors, Route037/G58's all-gap estimate is only

\[
O\!\left(\frac{N}{(\log N)^{8/5}}\right)
\]

at the local scale after the audited log accounting, whereas the needed safe local target is `o(N/log^2 N)`.  Thus it misses by `log^{2/5}N`.

G65 sharpens this endpoint further: even an optimistically diagonal-sharp `tau_2 x tau_2` organization of the all-gap F4 cell reaches only the physical benchmark `N/log^{9/5}N`, still short by `log^{1/5}N`, and the actual Route006 quotient-Mobius coefficient is an additional transport obstruction.

Therefore “medium-gap route applies near balance” means **partial cell coverage**, not complete factor-ratio coverage.

---

## 10. Why the high-order HB audits do not close the splice

G61 proves valuable high-order reductions:

- all `j=1` cells are covered;
- all unrestricted `j=2` cells are covered for `K>8`;
- all `j=3` cells in the balanced root geometry are covered by Triple for `K>24`.

But it simultaneously proves that the first stable low-effective-factor survivor is the pure four-unweighted-factor layer and that the survivor is not confined to the exact quarter point.  A relative-open prime-side exponent box near `(0.18,0.18,0.32,0.32)` remains.

G63's exact cross-layer compression replaces the stable tail by `-Lambda*H^{*3}` and finds the same relative-open long-`Lambda` geometry.  It also proves that bare Triple control does not directly delete the actual reflected Route006 term because of the coupled `mu(N-n)` factor.

G65 shows that the special localized `tau_2 x tau_2` structure does not recover the missing root-endpoint logarithm and that a bare F4 AP theorem cannot silently be promoted to the exact Route006 quotient-weighted form.

Thus G61–G65 make the proposed splice **less**, not more, automatic: they remove low-order decomposition artifacts while isolating a stable four-factor endpoint that remains unresolved.

---

## 11. Factor-ratio phase diagram for the canonical `Omega=3` root strip

Let `sigma<=1/4` be the smaller internal exponent of the root semiprime `D=p_1p_2`.

| `sigma` region | ratio `p_2/p_1` | genuinely proved status in the checked architecture |
|---|---|---|
| `sigma=1/4+O(loglog N/log N)` | `(log N)^{O(1)}` | **covered** for the canonical `Omega=3` sector by Route057 exact excision; deletion price `o(N/log N)` |
| `g<sigma<1/4` with fixed positive distance from `1/4` | `N^{c+o(1)}`, `c>0` | Route056 gives exact algebraic cancellation, but **not budget-safe globally**; G89 proves fixed-width aggregation restores `N/log N` scale |
| `g<sigma<769/3200` | fixed-power | one over-generous Lichtman MainProp subproduct (`nu=0.32`) can be exponent-feasible in part of this range, but this is **not a full physical-sector theorem** and source/coefficient hypotheses remain; no complete coverage claim is justified |
| `769/3200<=sigma<1/4` | fixed-power | the four-factor stress cell has **no Lichtman MainProp slot even at zero slack**; Maynard Triple/MainProp/SecondProp/Zhang and DoubleDivisor also fail; medium-gap only partial |
| **`121/500<sigma<249/1000`** | `N^{0.002..0.016+o(1)}` | **explicit open interval** after all checked routes; safely separated both from the MainProp threshold and Route057 polylog core |

The third row is intentionally not colored as “covered.”  The task explicitly asks for genuinely proved coverage, and existential feasibility of one MainProp slot for one subproduct is not a theorem for the full Route006 sector.

---

## 12. Routes that do not change the conclusion

- **Route019:** exact FI-neutralization / `Lambda*mu` rewrite; proves no cancellation theorem.  In the canonical semiprime-high-divisor branch the remaining Mobius variable is real parity data.
- **Routes020–022:** theorem-hypothesis mismatch/envelope analyses; they identify gaps rather than close them.
- **Routes023–024:** cross-`j` cancellation and Pascadi/Blomer interfaces do not provide a complete physical-sector theorem.
- **Routes025–030:** fixed-cell MainProp / large-sieve / `tau_5` analyses leave balanced and near-balanced endpoint obstructions; G53 explicitly warns that semiprime factor proportions must be tracked, not just total modulus size.
- **Routes031–034:** short/medium-prime extraction removes selected cells, not the four-factor simultaneous all-gap remainder or the full Route006 signed aggregate.
- **Route035/G57:** canonical `Omega=4` physical sector only; it is not an `Omega=3` theorem.
- **Routes036–037/G58:** balanced MainProp windows and medium-gap extension are cellwise; the `r=4` all-gap endpoint remains short, and global `r>=5` aggregation was itself not completely established by G58.
- **Route053/G70:** exact reciprocal first-difference bridge; the complete fixed-`m` derivative is transferred, not annihilated.
- **Route054:** low-complement `Omega=3` remainder is not uniformly little-`o` at the desired local scale.
- **Route055:** explicitly warns not to identify a prime-side F4 obstruction with a literal fixed-`Omega(m)` complement sector without a variable map.  Section 1 and Section 4 above keep those sides separate.
- **Route056:** exact composite-sector excision, useful only with a budgeted selected family.
- **Route057/G89:** solves the polylog core and explicitly leaves fixed-power factor-scale aggregation as the next target.

---

## 13. Missing referenced audit

The task packet requests `G61-G65`.  The workspace contains `G61`, `G62`, `G63`, and `G65`, but **no `outputs/G64/` directory**.  I did not invent or substitute a G64 verdict.  This absence does not weaken the negative conclusion because G61/G62/G63/G65 already leave the stable four-factor endpoint open, and G89 independently proves the physical fixed-width deletion-budget obstruction.

---

## 14. Final classification

| Claim | G95 verdict |
|---|---|
| Route057 removes the canonical polylog-balanced `Omega=3` root core | **verified from Route057/G89** |
| Route057 removes every fixed-power off-balanced internal semiprime ratio | **refuted** |
| Route056 algebraically cancels a selected fixed-power `Omega=3` sector | **yes** |
| such fixed-width cancellation is uniformly cheap enough for Route010 | **refuted by G89** |
| semiprime high divisor `d=p_1p_2` may be silently treated as Route006 AP modulus | **refuted; modulus is `k`** |
| reciprocal term can have semiprime AP modulus `k=p_1p_2` | **yes, exactly** |
| Lichtman MainProp covers every near-balanced reciprocal semiprime factor ratio | **refuted** |
| on `(0.242,0.249)`, any direct Lichtman slot works for the F4 stress cell | **no** |
| Maynard MainProp/SecondProp/Zhang/ExtendedTypeII closes that interval | **no** |
| Maynard Triple closes the F4 stress cell there | **no; best residual ceiling `<0.129` vs residual `0.18`** |
| either DoubleDivisor theorem closes it | **no; best root ceiling `N^{0.4266...}`** |
| Route033 medium-prime theorem is genuine | **yes, for its extracted medium-prime cells** |
| Route033/037 covers the simultaneous four-factor all-gap remainder | **no** |
| G61 high-order HB eliminates the stable four-effective-factor layer | **no; coefficient remains order one** |
| G63/G65 provide a hidden root-endpoint closure | **no** |
| complete off-balanced splice after Route057 | **refuted / open** |
| explicit open factor-ratio interval | **`121/500 < sigma < 249/1000`** |
| Goldbach conjecture | **open** |

## Bottom line

The parent may safely excise the Route057 polylog-balanced canonical `Omega=3` core.  It may **not** then declare every remaining off-balanced semiprime ratio covered by the old distribution routes.

A concrete surviving band is

\[
\boxed{0.242<\frac{\log p_1}{\log N}<0.249,
\qquad
p_1p_2=N^{1/2+o(1)},
\quad p_1<p_2.}
\]

It is outside the Route057 shell, lies inside G89's fixed-power physical strip, and is not covered by any genuinely proved full-sector theorem among the checked Maynard/Lichtman/DoubleDivisor/medium-gap routes.  The next parent step still needs a new estimate that keeps the exact Route006 side map and factor-scale aggregation—e.g. a structured switching/dispersion theorem for the unbalanced `Omega=3` residual-prime sector, or a support-aware one-sided bound strong enough to preserve the Route014 margin.

No Lean/lake command was run.  No push was performed.
