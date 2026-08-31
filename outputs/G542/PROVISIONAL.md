# G542 PROVISIONAL — blind hostile duplicate of the two-split MPSSh U1 component

Date: 2026-08-31
Status: **BLIND PROVISIONAL POSITIVE COMPONENT CERTIFICATE. Goldbach OPEN.**

This file is frozen before reading G505, G510, G524, G525, G526, Route229, Route233, Route234, or any synthesis derived from G526.

## Provisional verdict

On the hostile-certified Route200/205/213 primitive squarefree giant-prime/tiny-residual balanced Type-III component, write

\[
q=pr\asymp N^{1/2},\qquad r=N^{\rho+o(1)},\qquad
p=N^{1/2-\rho+o(1)},
\]
\[
T=P^{1/3}=N^{\beta/3+o(1)},\qquad
\frac9{16}<\beta<\frac7{12},\qquad 0\le \rho\le 2\beta-1.
\]

Split exactly two of the three balanced inverse variables into residue classes modulo `r`.  For a fixed pair of unit residues, the residual CRT character becomes a **unary** coefficient on the remaining variable, while the giant-prime factor is a three-variable prime-field product character.  Applying Macourt--Petridis--Shkredov--Shparlinski (2020), Theorem 6.1, `S`-bound, with the one-long/two-short assignment

\[
\boxed{X=T,\qquad Y=Z=T/r}
\]

and the Ayyad--Cochrane--Zheng interval multiplicative-energy estimate gives, after restoring the actual residue blocks by fractional moments,

\[
\boxed{
B_{2\mathrm{split}}
\lesssim
p^{1/4}T^{30/13}r^{23/52}.
}
\]

Hence

\[
B_{2\mathrm{split}}
\le
N^{1/8+10\beta/13+5\rho/26+o(1)}.
\]

Relative to the trivial balanced Type-III mass `T^3=N^beta`, the MPSSh gain is

\[
\boxed{
\delta_{\mathrm{MPSSh}}(\beta,\rho)
=\frac{24\beta-13-20\rho}{104}.
}
\]

Route200 requires recovery of

\[
\Delta_N(\beta)=\frac{16\beta-9}{24}.
\]

The strict fixed-margin inequality

\[
\delta_{\mathrm{MPSSh}}>\Delta_N
\]

is **exactly equivalent** to

\[
\boxed{68\beta+30\rho<39.}
\]

Thus the maximal source-legal polygon produced by the strongest exact-two-split MPSSh Theorem 6.1 assignment is

\[
\boxed{
\frac9{16}<\beta<\frac{39}{68},
\qquad
0\le\rho<\frac{39-68\beta}{30}.
}
\tag{P}
\]

The structural restriction `rho<=2beta-1` is automatically weaker throughout (P).  At the left wall `beta=9/16`, the formal residual ceiling is `rho<1/40`; the zero-height right endpoint is `beta<39/68`.

The provisional hostile verdict on the claimed polygon is therefore **PASS**, with one conceptual repair to the phrase “two is minimal”: two splits are minimal for turning the residual CRT factor into a unary coefficient and thereby entering the stronger separable `S` theorem.  They are **not** minimal for generic MPSSh legality, because Theorem 6.1 also has a `T`-bound allowing arbitrary bounded pairwise weights, so one split already gives a legal pair coefficient.  The one-split `T` route does not enlarge the tiny-residual polygon (P), and its `Y,Z<=sqrt(p)` condition blocks the dangerous near-upper-residual orientation beyond the old wall.

---

## 1. Blind inputs and fixed-N discipline

Used before this freeze:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G542.md`;
- Route200, the hostile-certified post-9/16 balanced Type-III geometry;
- Route213, the giant-prime/tiny-residual deficit map;
- Route205/216 only for the already-certified structural-core and restoration interface;
- Macourt--Petridis--Shkredov--Shparlinski 2020 primary arXiv TeX;
- Ayyad--Cochrane--Zheng 1996 primary author-hosted PDF.

No target averaging is introduced.  `N` is fixed throughout.  The modulus factorization `q=pr`, the frequency/numerator, and every exceptional divisor of `N` remain attached to this fixed target.

The forbidden G505/G510/G524/G525/G526 and Route229/233/234 family were not read before this freeze.

---

## 2. Exact MPSSh primary theorem interface

MPSSh define

\[
S(\mathcal X,\mathcal Y,\mathcal Z)
=\sum_{x,y,z}\alpha_x\beta_y\gamma_z e_p(xyz)
\]

for unary bounded coefficients, and the more general

\[
T(\mathcal X,\mathcal Y,\mathcal Z)
=\sum_{x,y,z}\rho_{x,y}\sigma_{x,z}\tau_{y,z}e_p(xyz)
\]

for arbitrary bounded pair coefficients.

Their Theorem 6.1 states:

- if `Y<=p^(1/2)`,
  \[
  S\lesssim
  p^{1/4}X^{3/4}Y^{21/26}Z^{1/2}E^\times(\mathcal Z)^{1/8};
  \]
- if `Y,Z<=p^(1/2)`,
  \[
  T\lesssim
  p^{1/8}X^{7/8}Y^{47/52}Z^{47/52}+XYZ^{3/4}.
  \]

Their notation `A\lesssim B` means `A<=p^{o(1)}B`.

This exact theorem asymmetry is why all `X,Y,Z` assignments must be checked rather than symmetrized by inspection.

---

## 3. CRT algebra and why two splits produce a unary coefficient

For the primitive squarefree component, `(p,r)=1` and each inverse variable is a unit modulo `q=pr`.  For `n=d\ell k`, Chinese remainder decomposition gives

\[
e_{pr}(K\overline n)
=
 e_p\!\left(K\overline r\,\overline d\,\overline\ell\,\overline k\right)
 e_r\!\left(K\overline p\,\overline d\,\overline\ell\,\overline k\right).
\tag{3.1}
\]

Split, for example,

\[
d\equiv a\pmod r,\qquad \ell\equiv b\pmod r,
\qquad (ab,r)=1.
\]

Then the second factor in (3.1) is

\[
e_r(C_{a,b}\overline k),
\qquad
C_{a,b}=K\overline p\,\overline a\,\overline b\pmod r,
\]

which is a bounded **unary** weight on `k`.  The first factor is exactly a prime-field product phase after taking the prime-field sets to be inverse images of the three dyadic integer blocks.  The inherited Möbius/kappa/log weights remain one-variable weights; smooth product localization can be tensorized at only `N^{o(1)}` cost.  Thus the theorem-facing object is an `S`-sum, not a heuristic trilinear form.

With only one residual split, say `d=a mod r`, the residual factor is

\[
e_r(C_a\overline\ell\,\overline k),
\]

a bounded pair weight in `(ell,k)`.  This is not an `S` coefficient but **is** source-legal for MPSSh's `T` theorem.  Consequently:

\[
\boxed{
\text{two splits are minimal for unary/separable-}S,
\text{ not for generic Theorem 6.1 legality.}
}
\]

Zero splits leave a genuine three-way residual coupling and do not fit either printed coefficient class without another argument.

---

## 4. Exact one-long/two-short set lengths

Each balanced variable has integer length

\[
T=N^{\beta/3+o(1)}.
\]

After fixing one residue modulo `r=N^{rho+o(1)}`, the corresponding block has cardinality

\[
U=T/r=N^{\beta/3-\rho+o(1)}
\]

(up to an endpoint error of one, harmless at fixed power).

After two splits the multiset of theorem set lengths is therefore exactly

\[
\boxed{\{T,U,U\}.}
\]

The inverse maps to `F_p` are injective on these blocks: `T<p` throughout the eventual polygon, `p` is coprime to `r`, and two distinct points in a block cannot differ by a multiple of `p`.

---

## 5. Translated/inverted interval multiplicative energy

A split block has the form

\[
d=a+rm,
\]

with `m` in an integer interval of length `U`.  Modulo the giant prime,

\[
\overline d
=\overline r\,(m+a\overline r)^{-1}.
\]

Thus the corresponding prime-field set is a nonzero scalar multiple of the inverse of a translated interval.

Ayyad--Cochrane--Zheng (1996) prove for an arbitrary four-dimensional interval box that the number of solutions to

\[
x_1x_2\equiv x_3x_4\pmod p
\]

is the expected main term plus

\[
O\!\left((B_1B_2B_3B_4)^{1/2}\log^2p\right).
\]

For a single interval `I` of length `U`, this gives

\[
E^\times(I)
\ll \frac{U^4}{p}+U^2\log^2p.
\]

Multiplicative energy is unchanged by inversion and by nonzero scalar multiplication.  Therefore for every split inverse block `Z`,

\[
E^\times(Z)
\ll \frac{U^4}{p}+U^2\log^2p.
\]

When `U<=sqrt(p)`,

\[
\boxed{E^\times(Z)\ll U^{2+o(1)}.}
\tag{5.1}
\]

This is the energy input used below; no heuristic “interval-like” assertion is needed.

---

## 6. Every exact-two-split `S` assignment

Insert (5.1) into MPSSh `S`:

\[
S\lesssim p^{1/4}X^{3/4}Y^{21/26}Z^{3/4}.
\tag{6.1}
\]

There are three inequivalent placements of the unique long set `T`.

### A. Long in X; shorts in Y,Z

\[
(X,Y,Z)=(T,U,U).
\]

This is the clean optimal orientation because both the theorem-restricted `Y` slot and the energy-bearing `Z` slot are short.

For actual residue-block sizes `U_a,U_b`, concavity gives

\[
\sum_a U_a^{3/4}\le r^{1/4}T^{3/4},
\qquad
\sum_b U_b^{21/26}\le r^{5/26}T^{21/26}.
\]

Therefore the two residue families restore with

\[
r^{1/4+5/26}=\boxed{r^{23/52}},
\]

and

\[
\boxed{
B_A\lesssim p^{1/4}T^{30/13}r^{23/52}.
}
\tag{6.2}
\]

### B. Long in Y; shorts in X,Z

\[
(X,Y,Z)=(U,T,U).
\]

The two split residue families occupy exponent-`3/4` slots, so the restoration is

\[
r^{1/4+1/4}=r^{1/2}.
\]

Thus

\[
B_B\lesssim p^{1/4}T^{30/13}r^{1/2},
\]

strictly worse for every `rho>0`.  Its fixed-margin inequality is

\[
68\beta+39\rho<39.
\]

It also puts the long set in the theorem-restricted `Y` slot.

### C. Long in Z; shorts in X,Y

\[
(X,Y,Z)=(U,U,T).
\]

The residue restoration is again

\[
r^{1/4+5/26}=r^{23/52},
\]

so it has the same power ledger as A.  However, now the energy-bearing slot is long and one must verify `T<=sqrt(p)`.  This condition is automatic inside (P), but orientation A is source-cleaner and needs only the short condition.

Hence A/C are tied at power level and B is strictly inferior.  There is no omitted permutation that improves the exponent.

---

## 7. MPSSh and energy side conditions

For orientation A,

\[
Y=Z=U=N^{\beta/3-\rho+o(1)}.
\]

The MPSSh condition and the ACZ energy simplification both require `U<=sqrt(p)`, namely

\[
\frac\beta3-\rho\le\frac14-\frac\rho2,
\]

or

\[
4\beta-6\rho\le3.
\]

This is automatic on (P), indeed already `beta<39/68<3/4` suffices for nonnegative `rho`.

For the tied orientation C, the extra long-energy condition

\[
T\le\sqrt p
\iff 4\beta+6\rho\le3
\]

is also automatic on (P), as checked exactly by the PowerShell checker.  Hence theorem side conditions do not shrink (P).

---

## 8. Exact exponent translation and full Route200 restoration

From (6.2),

\[
\begin{aligned}
\log_N B_A
&=\frac14\left(\frac12-\rho\right)
 +\frac{30}{13}\frac\beta3
 +\frac{23}{52}\rho+o(1)\\
&=\boxed{\frac18+\frac{10\beta}{13}+\frac{5\rho}{26}}+o(1).
\end{aligned}
\]

The trivial balanced mass is

\[
T^3=N^\beta.
\]

Thus the local theorem saves

\[
\delta_{\mathrm{MPSSh}}
=\beta-\left(\frac18+\frac{10\beta}{13}+\frac{5\rho}{26}\right)
=\frac{24\beta-13-20\rho}{104}.
\]

This local gain must not be confused with completion.  Route200 says the pre-existing bilinear shadow is deficient by

\[
\Delta_N(\beta)=\frac{16\beta-9}{24}.
\]

The MPSSh component is fixed-power negligible only with a fixed strict margin in

\[
\delta_{\mathrm{MPSSh}}-\Delta_N>0.
\]

Cross multiplication gives

\[
24(24\beta-13-20\rho)>104(16\beta-9)
\]

if and only if

\[
\boxed{68\beta+30\rho<39.}
\]

No `r^2`, no hidden residue cardinality, and no target-family average enters this comparison.

---

## 9. Hostile one-split comparator

One residual split leaves one short set `U=T/r` and two long sets `T`.  The residual phase is a legal pair coefficient for MPSSh `T`, so “one split is illegal” would be false.

The first `T` term is

\[
p^{1/8}X^{7/8}Y^{47/52}Z^{47/52}.
\]

Even before the theorem-range restriction, its best residue placement does not improve the tiny-residual two-split `S` frontier.  Moreover MPSSh `T` requires **both** `Y,Z<=sqrt(p)`.  With only one short set, at least one of `Y,Z` must be a long `T`, forcing

\[
T\le\sqrt p
\iff
4\beta+6\rho\le3.
\]

At the structural upper edge `rho=2beta-1` this becomes `beta<=9/16`; hence the one-split `T` orientation cannot simply cover the post-wall high-residual endpoint.  It is at most a narrow auxiliary component near the wall, not an enlargement of (P).

The second `T` term `XYZ^{3/4}` is easier in the present strip and is not the binding source term.

Thus two splits remain the minimal route to the **strong tiny-residual S saving** certified in (P).

---

## 10. Nonunit, zero/principal, exceptional-numerator and prime-power audit

### Prime-field nonunits

Each balanced integer variable is `~T`, while

\[
p=N^{1/2-\rho+o(1)}.
\]

On (P), `T<p` by a fixed power.  Hence a positive variable in the balanced box cannot be divisible by `p`; the inverse sets in `F_p` contain no zero.

### Residual nonunits

The Route200/205 component is the primitive reciprocal component.  Formula (3.1) exists only for `(d ell k,pr)=1`; after splitting, only unit residues modulo `r` occur.  Nonunit tuples are not silently estimated by MPSSh—they belong to the inherited gcd/nonprimitive sectors outside this primitive component.  Restricting the residue sums to units can only reduce the fractional-moment restoration bound.

### Zero/principal mode

G542 changes only the material nonzero balanced Type-III packet.  The hostile-certified pre-MPSSh integration removes the complete Route125 zero mode globally before the physical-`q` partition; no new sectorwise zero-mode claim is made here.  The principal/zero packet is therefore not being reconstructed or double-counted by the MPSSh estimate.

### Exceptional giant-prime numerator

The material frequency length is

\[
H=N^{\beta-1/2+o(1)}.
\]

For nonzero `|h|<=H`, one has `H<p` by a fixed power on (P), so the giant prime cannot divide `h`.  If the prime-field numerator contains the fixed target factor `N`, the only remaining exceptional case is `p|N`.  Since `p` is a fixed positive power exceeding `N^{1/3}` in the present region, only `O(1)` such giant primes can divide fixed `N`; their loss of the generic prime family gives a direct fixed-power saving far larger than the Route200 deficit.  No average over `N` is used.

A common factor between the residual numerator and `r` is harmless for the two-split step: the residual character is only a bounded unary coefficient, and no prime-field theorem is applied modulo `r`.

### Prime powers

The theorem is asserted only on the hostile-certified **primitive squarefree modulus component**.  The giant prime occurs to the first power: in this region `p>N^{1/3+o(1)}`, so `p^2` cannot divide a modulus `q~N^{1/2}`.  Repeated prime factors in the tiny residual are outside the squarefree component and are part of the inherited prime-power correction ledger; G542 does not relabel them as covered by MPSSh.

---

## 11. Signed weights, component scope, and family restoration

The MPSSh theorem permits arbitrary bounded unary coefficients.  The Type-III Möbius/kappa signs are therefore retained, not replaced by positive majorants before the theorem.  Divisor/log amplitudes and smooth Mellin/Fourier tensor cells contribute `N^{o(1)}` only and are absorbed by a fixed strict polygon margin.

The important residue restoration is exact and local:

\[
\sum_a U_a^s\le r^{1-s}\left(\sum_aU_a\right)^s,
\qquad 0<s<1.
\]

Applying this with `s=3/4` and `s=21/26` is the source of `r^(23/52)`.  Paying `r^2` would be a false family count and would destroy the actual theorem strength.

This is a **component theorem** for the balanced Type-III giant-prime/tiny-residual material nonzero packet.  It does not claim transition collars, every residual scale, other Vaughan sectors, or the whole U1/H5 packet.  The comparison with Route200's exact deficit is precisely the permitted way to splice the new relative saving into the already-certified family normalization.

---

## 12. Exact checker and provenance

`outputs/G542/CHECKER.ps1` uses integer arithmetic only.  It checked the strict claimed polygon on a rational grid and verified:

- equivalence of the saving inequality with `68 beta+30 rho<39`;
- the structural constraint `rho<2beta-1`;
- all best-assignment `sqrt(p)` conditions;
- the exact restoration comparison `23/52<1/2`;
- the left formal ceiling `rho=1/40` at `beta=9/16`;
- the zero-height right endpoint `beta=39/68`.

Primary/source SHA-256 values recorded before freeze:

- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- G542 task: `6b37502193dea92eaeaded0df1c7835134ad4c40e2d3623b0d83bc35fdc4f91b`;
- Route200: `1fbd0769ca06719c90bb2ece11df13bf22e79a8cfcd215d562afc766c4ee929c`;
- Route213: `27d258e8bef74d3d51aee927c6ae5d85c900b9e50425516dbe3ee24e19cd3e20`;
- Route205: `3178364aef9fd62da2f2e5dba5c7b01dcb081b6bba441c4d52023b21c389a5d6`;
- Route216: `ce567854620653a601a4de4d9ae4c29ce1d6c6e6d75131f5c4256b19bebb1794`;
- MPSSh decompressed primary TeX: `f8538608572f63747b9a7216638d491f65ab8728119381abf9bdc70a2ff58fa0`;
- MPSSh downloaded arXiv gzip: `08768ad9a5d0e3816939f03f58118280c27ee496e3261000755380481e640dff`;
- Ayyad--Cochrane--Zheng author-hosted primary PDF: `a208233520373a89b64ae6c8f93b29276a284eaa8fb3e529ea6093374d72ea6a`.

No Lean/lake was used.  No push was used.  Per the G542 task's infrastructure override, no Git/Python is used in the mathematical audit after the task packet was read.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
