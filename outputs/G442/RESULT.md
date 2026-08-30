# G442 RESULT — beyond the residual-free U1 beta=9/16 Irving/Vaughan barrier

Date: 2026-08-30
Durable child: `goldbach-g442-260830`
Logical session: `s_ee669f84a2557508b50e0616`

## Verdict

\[
\boxed{\textbf{NO NONEMPTY POST-}9/16\textbf{ STRIP IS PROVED FROM THE CHECKED CURRENT INPUTS.}}
\]

However G442 isolates the obstruction much more sharply than the raw `P^{-1/42}` deficit.

For the exact residual-free atom

\[
r=1,\qquad \tau=\beta,\qquad Q=N^{1/2},\qquad P=N^\beta,
\qquad \frac9{16}<\beta<\frac7{12},
\]

the **numerical strength of Irving's existing Lemmas 3.1 and 3.4 is already sufficient for every strict `beta<7/12`** provided one can replace the standard Vaughan worst split

\[
P^{2/3}\times P^{1/3}
\]

by a legal binary/Type-III decomposition with smaller-factor exponent `theta` in

\[
\boxed{
3-\frac{3}{2\beta}<\theta<\frac1{4\beta}.
}
\tag{1}
\]

The interval in (1) is nonempty **exactly** for `beta<7/12`, and collapses at the hostile top to

\[
\boxed{\theta=3/7.}
\]

Thus the sharpest structural diagnosis from G442 is:

> The post-`9/16` obstruction is no longer “Irving is too weak”. It is the inability of the checked prime decompositions to move the mandatory `1/3` Type-II small factor without creating an uncontrolled Type-III / large rough-Type-I sector.

Goldbach remains **OPEN**.

---

## 1. Baseline deficit

At the standard Vaughan endpoint, Irving Lemma 3.1 with `k=2` gives the binding term

\[
Q^{5/4}P^{2/3}.
\]

Since `N=Q^2`, its `N`-exponent is

\[
E_0(\beta)=\frac58+\frac{2\beta}{3}.
\]

Therefore the exact missing fixed-power gain for `beta>9/16` is

\[
\boxed{
N^{-\Delta_N(\beta)},
\qquad
\Delta_N(\beta)=\frac{16\beta-9}{24},
}
\tag{2}
\]

or, on the prime scale,

\[
\boxed{
P^{-\Delta_P(\beta)},
\qquad
\Delta_P(\beta)=\frac23-\frac{3}{8\beta}.
}
\tag{3}
\]

At the hostile top,

\[
\Delta_N(7/12)=\frac1{72},
\qquad
\Delta_P(7/12)=\frac1{42}.
\]

This confirms the task packet's `P^{-1/42}` top deficit.

---

## 2. The new G442 balance window

Suppose a legal decomposition has worst Type-II geometry

\[
L=P^{1-\theta},\qquad M=P^\theta,
\qquad \frac13<\theta\le\frac12,
\]

and Type-I rough coefficient length at most `P^theta`.

Irving Lemma 3.1 with `k=2` gives

\[
T_{II}
\ll Q^\varepsilon
\left(
Q^{5/4}P^{3/4-\theta/4}
+QP^{3/4+\theta/4}
\right),
\tag{4}
\]

while Lemma 3.4 gives the binding Type-I term

\[
T_I\ll Q^{3/2}P^\theta Q^\varepsilon.
\tag{5}
\]

Writing `P=Q^sigma`, `sigma=2 beta`, the three strict target inequalities reduce to

\[
\theta>3-\frac3\sigma,
\qquad
\theta<\frac1{2\sigma},
\qquad
\theta<\frac4\sigma-3.
\]

Throughout the G442 strip the Type-I bound is the tighter upper constraint, giving exactly (1). Its width is

\[
\boxed{
\frac{7-12\beta}{4\beta}.
}
\tag{6}
\]

A convenient midpoint is

\[
\theta_*(\beta)=\frac32-\frac{5}{8\beta}.
\tag{7}
\]

At this point the three margins below exponent `1` are

\[
1-E_I=\frac{7-12\beta}{8},
\]

\[
\boxed{
1-E_{II,1}=\frac{7-12\beta}{32},
}
\tag{8}
\]

\[
1-E_{II,2}=\frac{3(7-12\beta)}{32}.
\]

Hence a decomposition realizing (7) would yield

\[
\boxed{
N^{1-(7-12\beta)/32+o(1)}
}
\]

for every fixed strict `beta<7/12` using **already published Irving estimates**.

Exact rational verification is preserved in `checker.py` / `checker.out` (`PASS`).

---

## 3. Why standard alternative decompositions checked here do not realize (1)

Irving's Vaughan implementation uses `U=V<=P^{1/3}`. Before reclassification, Type I extends to `L<=U^2`, while Type II has `U<=L<=P/U`. The condition

\[
U^2\le P/U
\]

is exactly `U<=P^{1/3}` and is what allows the intermediate Type-I blocks to be reclassified as Type II.

Taking `U>P^{1/3}` does not simply improve the Type-II balance: it leaves a large rough-coefficient Type-I sector

\[
P/U<L\le U^2,
\]

for which Lemma 3.4 pays the wrong large factor. Unequal Vaughan parameters have the same minimax tradeoff: raising the lower Type-II cutoff enlarges the rough Type-I coefficient product.

Heath--Brown identities create additional variables, but a three-medium-factor cell

\[
P^{1/3}\times P^{1/3}\times P^{1/3}
\]

remains. Any binary grouping of it recreates

\[
P^{2/3}\times P^{1/3}.
\]

Therefore crossing `9/16` by decomposition requires a **genuine Type-III estimate or equivalent coefficient-sensitive grouping**, not merely a different naming of Vaughan/Heath--Brown factors.

No checked published attachment supplied such a Type-III estimate while preserving the Route125 varying-modulus family and fixed-target normalization.

---

## 4. Irving Lemmas 3.2/3.3 do not provide a hidden escape

Irving Lemma 3.2 gives, for fixed numerator,

\[
\sum_{q\sim Q}|W_{a,q}|
\ll
\left(1+\frac{a}{LMQ}\right)^{1/2}
\left(QLM^{1/2}+Q^{1/2}L^{5/4}M^{3/2}\right)(aQ)^\varepsilon.
\]

At

\[
L=P^{2/3},\qquad M=P^{1/3},
\]

this is

\[
QP^{5/6}+Q^{1/2}P^{4/3}.
\]

The second term is power-saving against `Q^2` exactly when

\[
P<Q^{9/8}.
\]

So fixed-numerator reciprocity reproduces the same `beta=9/16` boundary.

Lemmas 3.3/3.4 are Type-I inputs; their role is already visible in the upper constraint `theta<1/(4 beta)` of (1).

---

## 5. Direct Bettin--Chandee / reciprocal-energy routes are negative

After linearizing modulus absolute values and using additive reciprocity, an optimistic Bettin--Chandee bilinear model has terms

\[
P^{11/10}Q^{17/20},
\qquad
PQ^{7/8}.
\]

The latter is critical at `P=Q^{9/8}`, while the first is already too large in the target geometry.

Keeping the native material frequency as the third Bettin--Chandee variable and restoring the Route125 Poisson factor gives model terms

\[
QP^{19/20},
\qquad
PQ^{7/8},
\]

again with no post-`9/16` gain.

For Bourgain--Garaev type reciprocal energy, the decisive point is that Irving's binding term comes from the exact rational diagonal in

\[
\sum_{q\sim Q}J_M^{(k)}(q)
\ll (QM^k+M^{2k})M^\varepsilon.
\]

The `QM^k` contribution contains permutation solutions of the exact equality of reciprocal sums and therefore holds for every modulus. At `k=2` it is precisely the source of `Q^{5/4}P^{2/3}`.

Thus improving only the **off-diagonal** reciprocal-energy count after the same Hölder/absolute-value step cannot supply (3). One must avoid or exploit the diagonal before it is paid positively.

---

## 6. Preserving the exact Möbius sign in q is real, but present quantitative trace bounds are insufficient

The exact Route125 residual-free atom retains `mu(q)`. Reciprocity therefore exposes the genuine signed inner family

\[
\sum_{q\sim Q}\mu(q)W_{p,j}(q)e_p(-Nj\bar q)e(Nj/(pq)).
\tag{9}
\]

For prime `p`, the rational phase `q\mapsto e_p(-Nj/q)` is a bounded-conductor nonexceptional trace function away from the negligible `p|N` case.

This is a genuinely different route because it does **not** take the Irving modulus absolute value first.

### Korolev--Shparlinski 2018

Their theorem reaches lengths `Q>P^{1/2+epsilon}`, which includes the whole target strip, but gives only a logarithmic saving. This cannot repair a fixed-power deficit.

### Fouvry--Kowalski--Michel Theorem 1.7

Put

\[
Q=P^\rho,
\qquad
\rho=\frac1{2\beta}\in\left(\frac67,\frac89\right).
\]

The strongest explicit smooth Möbius-trace saving available from their theorem is

\[
\boxed{
\delta_{\rm FKM}^{\max}
=\frac\rho6-\frac18
=\frac1{12\beta}-\frac18.
}
\tag{10}
\]

It runs from

\[
\frac5{216}
\quad\text{at }\beta=9/16
\]

to

\[
\frac1{56}
\quad\text{at }\beta=7/12.
\]

If the outer prime family is then paid trivially, (9) needs

\[
\boxed{
\delta>1-\rho=1-\frac1{2\beta},
}
\tag{11}
\]

which is `1/7` at the hostile top. Exact checking shows (10) is smaller than (11) throughout the entire target strip. Hence FKM gives no new G442 interval even in an optimistic smooth/tensorized version of (9).

### Korolev 2016/17 multiplicative-coefficient Kloosterman theorem

Korolev's Theorem 5 is structurally closer and gives

\[
\sum_{n\le x}\mu(n)e_p(an^{-1}+bn)
\ll_\varepsilon xp^{-c\varepsilon^4}
\]

for prime modulus and `x>=p^{1/2+epsilon}`.

But the published statement exposes only an unspecified absolute `c>0`; it does not certify the explicit gain demanded by (11), nor enough to promote the weaker `1/42` hybrid target. It is therefore a **near-miss**, not a proved G442 attachment.

---

## 7. 2025--26 complete-Kloosterman inputs do not match the varying-modulus coefficient geometry

Blomer--Pascadi 2026 gives strong fixed-modulus bilinear complete-Kloosterman estimates, including a `c^{-1/32}` saving in the critical square-root regime.

The G442 incomplete reciprocal-prime family is different. Completing it separately modulo each `q` creates a dual coefficient array depending on `q` and destroys the single modulus-independent short integer-interval coefficient geometry required for direct application. In reciprocal language, short physical support is sent to inverse images such as `\bar l (mod q)` rather than a common short interval.

Applying a fixed-modulus complete theorem separately and then summing all `q~Q` does not recover Irving's varying-modulus average saving. No coefficient-stable completion/dispersion bridge was found.

The 2026 Dong--Robles--Zeindler Kloosterman-fraction preprint was also checked at current arXiv v2 metadata. Its author correction says a missed `L^2` factor changes `L^5` to `L^7` and the corrected argument no longer yields the claimed improved bound; it is not usable as positive input.

---

## 8. Sharpest theorem interfaces left by G442

### A. Preferred structural / Type-III target

For each fixed

\[
\frac9{16}<\beta<\frac7{12},
\]

construct a prime-support decomposition with a legal balance parameter satisfying (1). Existing Irving Lemmas 3.1/3.4 then suffice, with explicit midpoint margin (8).

Near the hostile top this asks for an effective balance approaching

\[
\boxed{P^{4/7}\times P^{3/7}}
\]

rather than `P^{2/3} x P^{1/3}`.

### B. Weakest direct improvement of the existing Irving endpoint

Replace the binding term by

\[
Q^{5/4}P^{2/3-\gamma}
\]

with

\[
\boxed{
\gamma>\frac23-\frac{3}{8\beta}.
}
\tag{12}
\]

Uniformly to `beta->7/12`,

\[
\boxed{\gamma>1/42+\varepsilon}
\]

suffices.

Because the old term is generated by the exact rational diagonal, (12) requires a coefficient-sensitive/pre-diagonal or genuinely multilinear mechanism.

### C. Signed Möbius/modulus-average target

A direct averaged theorem for (9) must gain

\[
P^{-\delta},
\qquad
\delta>1-\frac1{2\beta},
\]

reaching `P^{-1/7-epsilon}` at the top. This is quantitatively stronger than target B, so it is not currently the weakest route.

---

## 9. Final classification

| Interface | G442 status |
|---|---|
| Standard Irving Lemma 3.1 + Vaughan | **sharp `beta=9/16` no-go** |
| Irving Lemma 3.2 fixed numerator | **same bad-endpoint barrier** |
| Unequal/plain Vaughan reparameterization | **does not realize the needed balance without a large rough Type-I sector** |
| Heath--Brown without a new Type-III estimate | **binary regrouping recreates `2/3 x 1/3`** |
| Bettin--Chandee direct reciprocity | **negative exponent map** |
| Bettin--Chandee with material frequency as third variable | **negative exponent map** |
| Bourgain--Garaev off-diagonal reciprocal energy | **cannot remove exact rational diagonal after standard Hölder** |
| Preserved `mu(q)` reciprocity | **genuine alternative structure** |
| Korolev--Shparlinski 2018 | **legal range, logarithmic saving only** |
| FKM Theorem 1.7 | **explicit power saving, quantitatively insufficient** |
| Korolev multiplicative Kloosterman Theorem 5 | **power-saving near-miss; exposed exponent is not quantitatively certifiable for G442** |
| 2025--26 complete-Kloosterman inputs | **no legal varying-modulus coefficient bridge found** |
| Nonempty `9/16<beta<7/12` strip proved | **NO** |
| Exact new structural target | **balance window (1), top `theta=3/7`** |
| Uniform direct gain target | **`P^{-1/42-epsilon}`** |
| Goldbach conjecture | **OPEN** |

## Goldbach

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
