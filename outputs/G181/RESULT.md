# G181 RESULT — hostile duplicate: Chapman–Mudgal determinant counting does not transfer to Route090

Date: 2026-08-30  
Durable child: `goldbach-g181-260829`  
Logical session: `s_508fe1bd83196ee14f3c4aa9`

## Executive verdict

**DIRECT NO-MATCH for every genuine fixed-power high-high Route090 box.**

Chapman–Mudgal, *Counting solutions to the quadratic determinant equation*, arXiv:2605.15434v1, proves strong **unweighted sharp symmetric-cube** asymptotics for

\[
T(H,X)=\#\{(x_1,x_2,x_3,x_4)\in[-X,X]^4\cap\mathbb Z^4:
 x_1x_2-x_3x_4=H\}.
\]

Their general Theorem 1.1 has error `O(X^{3/2+epsilon})`; their special Theorem 1.3 has the much stronger `O(X^{1+epsilon}+X^epsilon|H-X^2|)` error, hence square-root cancellation when `H=X^2+O(X)`. The latter gain comes from an exact sharp-boundary symmetry: in §8 / Lemma 8.1 a physical interval has length `u+O(sigma)`, so it can be completed to a whole residue system modulo `u` and estimated by Ramanujan sums.

Route090 does **not** present such an object. Independently re-expanding its second moment gives, for `g=(b,d)`,

\[
b=gb_0,\qquad d=gd_0,\qquad (b_0,d_0)=1,
\]

and two solutions

\[
ba_1+dc_1=N,\qquad ba_2+dc_2=N.
\]

Writing the off-diagonal displacement as `ell != 0`,

\[
a_1-a_2=d_0\ell,\qquad c_1-c_2=-b_0\ell,
\]

one gets the exact determinant identity

\[
\boxed{a_1c_2-a_2c_1=\frac{N\ell}{g}.}
\tag{G181.1}
\]

Thus the determinant is **not fixed** across the Route090 second moment: it varies with both the gcd layer `g` and the displacement `ell`.

More seriously, Route090 uses complete **positive smooth dyadic shells** in `a,c`, whereas Chapman–Mudgal's `H=X^2+O(X)` mechanism is a **sharp centered cube** phenomenon. If a Route shell has

\[
\kappa A\le a_i\le K A,\qquad \kappa C\le c_i\le K C
\qquad(\kappa,K>0\text{ fixed}),
\]

then after embedding into the smallest symmetric cube `[-X,X]^4`, with `X=K\max(A,C)`, every Route determinant satisfies

\[
|a_1c_2-a_2c_1|
\le (K^2-\kappa^2)AC.
\tag{G181.2}
\]

If `A=C`, (G181.2) is a fixed positive proportion below `X^2=K^2A^2`; if `A/C` is power-unbalanced, the gap is even larger. Hence a complete positive dyadic shell does **not** lie in the Chapman–Mudgal `H=X^2+O(X)` regime at all. This is not a cosmetic sharp/smooth issue: their paper itself stresses that the smooth analogue only has the weaker `X^{3/2+epsilon}` error, and their §8 proof uses the exact completion of sharp intervals modulo `u`.

Finally, the Route090 second moment is a signed four-Mobius sum. Chapman–Mudgal count with coefficient `1`. Their asymptotic **error term cannot be used as an upper bound for an arbitrarily signed or Mobius-weighted subfamily**. The only direct legal consequence is absolute domination by the entire unweighted count, including its main term. In a genuine high-high box this is never enough: if

\[
AC=N^{1+\delta},\qquad BD=N^{1-\delta},\qquad \delta>0,
\]

then the Route lattice length in gcd layer `g` is

\[
T_g\asymp \frac{Ng}{BD},
\]

the diagonal is `N log^{O(1)}N`, but the unsigned off-diagonal volume is

\[
\asymp \frac{N^2}{BD}N^{o(1)}=N^{1+\delta+o(1)}.
\tag{G181.3}
\]

An unweighted determinant theorem supplies no cancellation factor of size `T_1=N/(BD)=N^delta`. In the balanced box `A=C=X=N^{(1+\delta)/2}`, the full Chapman–Mudgal main-scale count is `X^2=N^{1+\delta}`, exactly the same power as the trivial Route090 second moment. In an unbalanced box, padding to `X=max(A,C)` makes the bound worse.

Therefore **no fully legal fixed-power Route090 box survives direct transfer of any Chapman–Mudgal theorem.** Their general `X^{3/2+epsilon}` error has interesting numerology if one illegally assumes a Mobius-weighted shell asymptotic, but no theorem in the paper provides that weighted/rectangular/smooth statement. The special `X^{1+epsilon}` Ramanujan-symmetry theorem is even farther away: it is a sharp-cube boundary effect that misses complete Route090 dyadic shells before Mobius weights are even considered.

Goldbach remains open.

---

## 1. Exact Route090 lattice and determinant

Fix a smooth Route090 box

\[
a\asymp A,\quad c\asymp C,\quad b\asymp B,\quad d\asymp D,
\qquad AB\asymp CD\asymp N.
\]

For fixed `b,d`, set `g=(b,d)`, `b=gb_0`, `d=gd_0`, with `(b_0,d_0)=1`. The equation

\[
ba+dc=N
\]

has solutions only if `g|N`. If `(a_*,c_*)` is one solution, then all solutions are

\[
a=a_*+d_0t,\qquad c=c_*-b_0t.
\tag{1.1}
\]

The active `t` interval has length

\[
T_g\asymp \min(A/d_0,C/b_0)\asymp \frac{Ng}{BD}.
\tag{1.2}
\]

For two solutions corresponding to `t_1,t_2`, put

\[
\ell=t_1-t_2.
\]

Then

\[
a_1-a_2=d_0\ell,
\qquad
c_1-c_2=-b_0\ell.
\tag{1.3}
\]

To compute the determinant, multiply the first target equation by `c_2`, the second by `c_1`, and subtract:

\[
b(a_1c_2-a_2c_1)=N(c_2-c_1)=Nb_0\ell.
\]

Since `b=gb_0`,

\[
a_1c_2-a_2c_1=N\ell/g.
\tag{1.4}
\]

Equivalently Cramer's rule applied to

\[
\begin{pmatrix}a_1&c_1\\a_2&c_2\end{pmatrix}
\binom bd=\binom NN
\]

recovers

\[
b=\frac{N(c_2-c_1)}{a_1c_2-a_2c_1},
\qquad
d=\frac{N(a_1-a_2)}{a_1c_2-a_2c_1}.
\]

So a Route quadruple determines the short-factor pair `(b,d)` once the determinant is nonzero, but the determinant itself is the variable quantity (1.4).

The diagonal `ell=0` has determinant zero and is outside Chapman–Mudgal's positive-determinant hypotheses. Route090 already handles that diagonal directly, so this is not a loss; it simply confirms that Chapman–Mudgal could only ever speak to the off-diagonal.

---

## 2. What Chapman–Mudgal actually proves

Primary source: Jonathan Chapman and Akshat Mudgal, *Counting solutions to the quadratic determinant equation*, arXiv:2605.15434v1, 14 May 2026, read throughout.

### Theorem 1.1 — general sharp cube

For the unweighted count in a single common cube,

\[
T(H,X)=\sigma_\infty(H/X^2)\mathfrak S_H X^2+O_\varepsilon(X^{3/2+\varepsilon}).
\tag{2.1}
\]

The proof reduces sharp arithmetic-progression endpoint errors to incomplete Kloosterman sums. The four coordinate cutoffs all have the same size `X` and are sharp.

### Theorem 1.3 — special sharp symmetry

Writing `Delta=H-X^2`,

\[
T(H,X)=\left(\frac8{\zeta(2)}-4\right)
\left(\sum_{q\mid H}\frac1q\right)X^2
+O_\varepsilon(X^{1+\varepsilon}+X^\varepsilon|\Delta|).
\tag{2.2}
\]

So when `H=X^2+O(X)`, the error is `O(X^{1+epsilon})`.

The paper explicitly explains why this is special. In §8, for every fixed modulus-like variable `u`, the sharp admissible interval `I_u` satisfies

\[
|I_u|=u+O(|\Delta|/(qX)).
\]

Lemma 8.1 then adds/removes `O(sigma)` boundary points so that `I_u` becomes a **complete interval modulo `u`**. The resulting complete exponential sum is a Ramanujan sum, avoiding the incomplete Kloosterman loss that produces `X^{3/2}` in Theorem 1.1.

This exact interval-completion mechanism is the theorem, not an incidental proof choice.

### The paper's own smooth comparison

The introduction compares the sharp count with a smooth compactly supported weight and records the Heath-Brown-type smooth error `O(X^{3/2+epsilon})`. It explicitly notes that the sharp Theorem 1.3 square-root error is much stronger than the known smoothened analogue.

Therefore it is invalid to say that Route090's smooth dyadic localization makes Theorem 1.3 easier to apply. The strongest Chapman–Mudgal phenomenon is tied to the sharp boundary.

---

## 3. The `H=X^2+O(X)` regime misses a complete Route090 dyadic shell

Route090's `a,c` variables are positive divisors and a complete smooth dyadic shell has support bounded away from zero. Write, for fixed support constants,

\[
\kappa A\le a_1,a_2\le KA,
\qquad
\kappa C\le c_1,c_2\le KC,
\qquad 0<\kappa<K.
\tag{3.1}
\]

Assume first `A>=C`. To apply a Chapman–Mudgal symmetric cube without losing any Route point, one needs at least

\[
X=KA.
\]

Within (3.1), positivity gives

\[
|a_1c_2-a_2c_1|
\le K^2AC-\kappa^2AC
=(K^2-\kappa^2)AC.
\tag{3.2}
\]

If `A=C`, then

\[
|H|\le \left(1-\frac{\kappa^2}{K^2}\right)X^2.
\tag{3.3}
\]

The gap from `X^2` is a fixed multiple of `X^2`, not `O(X)`. Therefore no determinant realized by the complete shell satisfies the Theorem 1.3 symmetry condition for large `X`.

If `A>C`, then

\[
\frac{|H|}{X^2}\ll \frac CA<1,
\]

and any power aspect ratio makes `H/X^2 -> 0`. The special theorem is even more impossible.

This gives a clean geometric no-match **before** considering Mobius signs.

### Cumulative fantasy

If one discards the dyadic lower cutoffs and instead works with cumulative variables `0<a_i,c_i<=X`, then `H` can approach `X^2`. Even in that fantasy, (1.4) implies

\[
\ell=\frac{gX^2}{N}+O\left(\frac{gX}{N}\right).
\tag{3.4}
\]

In a balanced high-high box `B,D~N/X`, hence `g<=min(B,D)\ll N/X`, so the width in `ell` in (3.4) is `O(1)`. Thus each gcd layer sees at most `O(1)` displacement values in the square-root-symmetry window. These are endpoint-scale displacements, not the full `|ell|\lesssim T_g` family that dominates the Route090 second moment.

So even replacing the legal shell by an illegal cumulative object would not turn Theorem 1.3 into a second-moment theorem.

---

## 4. Aspect ratios and integer rescaling do not rescue the special theorem

Let

\[
A=N^\alpha,\qquad C=N^\gamma,
\qquad m=\max(\alpha,\gamma),
\qquad \alpha+\gamma=1+\delta.
\]

The minimal common Chapman–Mudgal side is `X~N^m`. The Route determinant has natural maximum scale

\[
AC=N^{1+\delta},
\]

whereas

\[
X^2=N^{2m}.
\]

If `alpha != gamma` by a fixed amount, then

\[
AC/X^2=N^{-|\alpha-\gamma|}\to0.
\]

Thus power-unbalanced Route090 boxes are far from the `H~X^2` surface.

One can try to multiply the shorter coordinate family by an integer factor `r~A/C` so that all four rescaled coordinates have comparable sizes. This multiplies the determinant by `r` and can make its natural scale comparable to `A^2`. But it does **not** produce the Chapman–Mudgal theorem needed here:

1. the rescaled shorter coordinates lie in the divisibility sublattice `r\mathbb Z`;
2. Route smooth shell lower cutoffs remain, so the determinant stays a fixed proportion below the extremal cube value;
3. dropping the divisibility restriction only gives an unweighted full-cube upper bound with its `X^2` main term;
4. Chapman–Mudgal do not state a square-root theorem for such anisotropic/divisibility-weighted sublattices.

Hence rescaling changes the appearance of the box but does not create a legal theorem interface.

---

## 5. Sharp box versus smooth shell: why inclusion-exclusion is not available

A natural attempted repair is to recover a smooth dyadic shell from sharp cube counts by partial summation or inclusion-exclusion.

That would require a theorem uniform in four independent coordinate cutoffs,

\[
|x_1|\le X_1,\quad |x_2|\le X_2,
\quad |x_3|\le X_3,\quad |x_4|\le X_4,
\]

or at least a family of rectangular cumulative counts whose mixed finite differences isolate the shell. Theorem 1.3 supplies only the common-side centered cube `X_1=X_2=X_3=X_4=X`. Mixed lower cutoffs in `a_1,a_2,c_1,c_2` cannot be generated from this one-parameter family without introducing rectangular terms outside the theorem.

More importantly, the §8 improvement is not stable under smoothing. The sharp endpoint interval `I_u` has nearly exactly one complete residue system modulo `u`; a general smooth coefficient on `v` is not a complete Ramanujan sum. The paper itself identifies the smooth analogue as having the weaker `X^{3/2+epsilon}` error.

Thus neither “smooth is harmless” nor “partial summation preserves the square-root gain” is licensed.

---

## 6. Mobius coefficient weights destroy the only useful interpretation of the error term

The Route090 block is

\[
M_{b,d}(N)=\sum_{ba+dc=N}\mu(a)\mu(c)W_{b,d}(a,c).
\]

Its square expands to

\[
\sum_{a_1,c_1,a_2,c_2}
\mu(a_1)\mu(c_1)\mu(a_2)\mu(c_2)
W_1W_2
\mathds 1_{ba_i+dc_i=N}.
\tag{6.1}
\]

Chapman–Mudgal's theorem corresponds to coefficient `1` on all determinant solutions in a cube. An asymptotic formula

\[
\#\mathcal S=M+O(E)
\]

does **not** imply

\[
\left|\sum_{x\in\mathcal S}\varepsilon_x\right|\ll E
\]

for an arbitrary bounded sign pattern `epsilon_x`; it only implies the trivial bound by `#S`. The Mobius coefficient in (6.1) is exactly such an extra arithmetic weight from the theorem's point of view.

Therefore the only direct legal use of Chapman–Mudgal is

\[
|\text{Route signed sub-sum at fixed }H|
\le T(|H|,X),
\]

up to harmless logarithmic/smooth coefficient bounds and after padding to a cube. This uses the **entire main term**, not merely the error.

In every fixed-power strict high-high box, this is too large.

---

## 7. Restoring the Route090 family-size factors

For fixed gcd `g`, the number of short-factor pairs `(b,d)` in the box is at most

\[
\ll \frac{BD}{g^2}.
\tag{7.1}
\]

The lattice length is (1.2):

\[
T_g\asymp\frac{Ng}{BD}.
\]

### Diagonal

The diagonal contribution is at most one copy of the lattice length per `(b,d)`:

\[
\frac{BD}{g^2}\frac{Ng}{BD}=\frac Ng.
\]

Summing `g|N` gives

\[
\operatorname{Diag}\ll N\log^{O(1)}N.
\tag{7.2}
\]

### Unsigned off-diagonal volume

Without Mobius cancellation,

\[
\frac{BD}{g^2}T_g^2
\asymp \frac{N^2}{BD}.
\tag{7.3}
\]

This is independent of `g` up to divisor multiplicity. Hence

\[
\sum_{b,d}|M_{b,d}|^2
\ll_{\rm trivial}\frac{N^2}{BD}N^{o(1)}.
\tag{7.4}
\]

At `BD=N^{1-delta}`,

\[
(7.4)=N^{1+\delta+o(1)}.
\]

Route090 needs `N log^C N`, so one needs essentially a full factor

\[
T_1=\frac{N}{BD}=N^\delta
\]

of cancellation in the dominant gcd layer.

### Fixed displacement

For a typical fixed `ell` with `|ell|\ll T_g`, the Route **unweighted** subset itself has size approximately

\[
\frac{BD}{g^2}(T_g-|\ell|)_+\asymp \frac Ng
\tag{7.5}
\]

before boundary constants. There are `~T_g` such displacements. Summing (7.5) restores (7.3).

Chapman–Mudgal does not provide a sign cancellation across these `ell` strata. It simply counts positive points on each determinant surface.

---

## 8. Balanced box: the strongest possible direct comparison is still trivial scale

Take the most favorable geometry

\[
A=C=X=N^t,
\qquad B=D=N^{1-t},
\qquad t>1/2.
\]

Then

\[
\delta=2t-1,
\qquad T_1=N^\delta,
\qquad X^2=N^{2t}=N^{1+\delta}.
\]

The general Chapman–Mudgal count at one fixed determinant has main scale `X^2=N^{1+delta}`. Therefore absolute domination by a full determinant surface is already as large as the **entire trivial Route second moment**. It is not a diagonal-order estimate.

The special Theorem 1.3 error would be `X^{1+epsilon}`, but:

1. the complete positive dyadic shell has no determinant in the `H=X^2+O(X)` window by §3;
2. even for a cumulative fantasy, only `O(1)` endpoint displacements per gcd layer lie there;
3. the theorem controls the unweighted full count minus its own explicit main, not the Mobius-weighted Route subset;
4. one cannot discard the `X^2` main when taking an absolute upper bound for the signed subfamily.

So there is no surviving balanced high-high box.

---

## 9. The tempting `X^{3/2}` numerology is not a theorem transfer

It is worth recording one numerical near-miss so it is not rediscovered later as a false shortcut.

In the balanced box above, suppose **counterfactually** that Chapman–Mudgal Theorem 1.1 extended to the exact Route smooth Mobius-weighted shell and that one could keep only its error `X^{3/2+epsilon}` for each determinant stratum. There are `T_1=N^{2t-1}` displacement strata, so the total would be

\[
T_1X^{3/2}
=N^{(2t-1)+(3t/2)}
=N^{7t/2-1}.
\tag{9.1}
\]

This is at most `N^{1+o(1)}` when

\[
t\le 4/7.
\]

Route094's unresolved symmetric high-high region starts at `t>=17/33`. Hence the purely exponent-level overlap

\[
17/33\le t\le4/7
\]

is nonempty.

**This overlap is not a legal covered box.** It depends on exactly the two steps Chapman–Mudgal do not provide: a smooth/rectangular Mobius-weighted determinant asymptotic and permission to use the unweighted counting error rather than the main-scale count for that signed subfamily.

This is the sharpest “numerology only” positive signal found in G181. It may motivate a genuinely new weighted determinant theorem, but it cannot be promoted as current literature coverage.

---

## 10. No-match certificate

**Proposition (G181 hostile certificate).** Fix a Route090 complete smooth high-high box with

\[
AB\asymp CD\asymp N,
\qquad AC=N^{1+\delta},
\qquad BD=N^{1-\delta},
\qquad \delta>0.
\]

No theorem in Chapman–Mudgal arXiv:2605.15434v1 directly implies

\[
\sum_{b\asymp B}\sum_{d\asymp D}|M_{b,d}(N)|^2
\ll N(\log N)^C
\]

for every fixed admissible `N`.

The failure is certified at several independent levels:

1. **Variable determinant.** Off-diagonal pairs have determinant `H=N ell/g`; there is no single fixed determinant.
2. **Sharp/smooth mismatch.** Route090 uses smooth dyadic shells; the Chapman–Mudgal `X^{1+epsilon}` mechanism is a sharp-cube endpoint symmetry and the paper's smooth comparison only has `X^{3/2+epsilon}`.
3. **Symmetry-window mismatch.** Because a complete positive dyadic shell is bounded away from zero, its determinants are a fixed proportion below the extremal `X^2` of the minimal centered cube. Hence Theorem 1.3 does not hit the shell at all.
4. **Aspect ratios.** If `A/C` is power-unbalanced, padding to a common cube makes `H/X^2` tend to zero. Integer rescaling creates divisibility sublattices and does not restore the theorem.
5. **Coefficient mismatch.** The theorem is unweighted. Route090 has four Mobius coefficients plus smooth packet weights. The unweighted asymptotic error is not a bound for the signed weighted subset.
6. **Family-size normalization.** Restoring `(b,d,ell)` gives unsigned off-diagonal volume `N^2/(BD)=N^{1+delta}`. The target is `N polylog`; a full lattice-length cancellation factor is missing.
7. **Full-count domination is too large.** In the best balanced case the Chapman–Mudgal main-scale count `X^2` is `N^{1+delta}`, exactly the trivial Route second-moment power. Unbalanced padding is worse.

Therefore the direct Chapman–Mudgal theorem transfer covers **no genuine fixed-power Route090 box**.

A new theorem could still be valuable if it proved a **Mobius-weighted, anisotropic/smooth determinant estimate** compatible with the fixed-target constraints and supplied cancellation after the `(b,d,ell)` family is restored. That is new input, not a corollary of arXiv:2605.15434.

---

## 11. Parent-safe promotion

The safe parent summary is:

> Chapman–Mudgal does not currently move the Route094 frontier. In the Route090 second moment, two solutions with the same short factors satisfy the exact determinant identity `a1*c2-a2*c1=N*ell/g`, so the determinant varies with displacement and gcd. Their strongest `H=X^2+O(X)` theorem is a sharp symmetric-cube boundary phenomenon: §8 completes an interval of length `u+O(sigma)` to a full residue system and uses Ramanujan sums. A complete positive smooth dyadic Route shell is bounded away from zero, hence after embedding in its minimal cube its determinant is bounded a fixed proportion below `X^2`; power-unbalanced shells are farther away. The paper has no smooth/rectangular/divisibility-weighted analogue with the same error. More decisively, its count is unweighted, while Route090 needs a signed four-Mobius second moment. The theorem's error cannot be applied to arbitrary Mobius coefficients; only the full count can dominate, and in the balanced high-high box that full count is `X^2=N^{1+delta}`, the same power as the trivial Route second moment `N^2/(BD)`. Restoring the `(b,d,ell)` family therefore leaves the full missing factor `T=N/(BD)`. No fixed-power Route090 box is legally covered. There is only a numerological hypothetical overlap `17/33<=t<=4/7` if a new weighted smooth determinant theorem with the general `X^{3/2}` error could be proved.

Goldbach remains open.

---

## 12. Sources read

Project sources read in full:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G181.md`
- `synthesis/PARENT_ROUTE_089_BV_BC_root_bridge_to_high_high_parity.md`
- `synthesis/PARENT_ROUTE_090_high_high_short_factor_second_moment_target.md`
- `synthesis/PARENT_ROUTE_094_certified_symmetric_coordinate_phase_diagram.md`
- `outputs/G169/RESULT.md`
- `outputs/G169/TRACE.md`

Primary source read throughout:

- Jonathan Chapman and Akshat Mudgal, *Counting solutions to the quadratic determinant equation*, arXiv:2605.15434v1 (14 May 2026), especially Theorems 1.1 and 1.3, Lemmas 6.3 and 8.1, and §§3, 6, 8. Primary HTML: `https://arxiv.org/html/2605.15434v1`.

No Lean/lake command was run. No push was performed. All G181-owned writes are confined to `outputs/G181/TRACE.md` and `outputs/G181/RESULT.md`.
