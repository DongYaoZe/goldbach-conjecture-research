# Parent Route 094 鈥?certified phase diagram in the symmetric two-M枚bius coordinate

Date: 2026-08-29
Status: synthesis of hostile-certified Routes088/091/092/093 and G165/G166/G170鈥揋173. No Goldbach closure.

## 1. Coordinates

On the complete smooth d>1 Route086 box write
\[
a\asymp A=N^\alpha,\quad c\asymp C=N^\gamma,
\]
with product shares
\[
ab\asymp\lambda N,\qquad cd\asymp\rho N,
\qquad \lambda,\rho\ge\log^{-K}N
\]
for fixed K after Route092 endpoint deletion. Put
\[
s=\alpha+\gamma,\qquad m=\max(\alpha,\gamma).
\]
All statements below refer to complete a,c shells, not arithmetic sub-sectors, and exclude the special d=1 atom.

## 2. Off-zero region certified by Route088

G165/G166 prove the direct Poisson鈫払ettin鈥揅handee exponents
\[
E_1=\frac3{20}+\frac7{10}s+\frac14m,
\qquad
E_2=\frac78s+\frac18m.
\]
Every compact region satisfying
\[
\max(E_1,E_2)<1
\]
is removable with a fixed power saving, uniformly in even N. Route092 shows polylogarithmic additive shares change only logarithmic factors.

In the current near-root range E1 is the binding inequality. It is
\[
\boxed{14s+5m<17.}
\]
If \(\alpha\ge\gamma\), this is \(19\alpha+14\gamma<17\); the reflected inequality holds in the other half-plane.

Special slices:
- center \((1/2,1/2)\): error \(N^{39/40+o(1)}\);
- root line \(s=1\): exact open interval \(2/5<\alpha,\gamma<3/5\);
- symmetric line \(\alpha=\gamma=t\): direct BC through \(t<17/33\).

If \(s<1\) by a fixed amount, the first nonzero Poisson mode is already outside the natural smooth frequency range; repeated integration by parts gives arbitrary fixed power saving even before BC.

## 3. Zero modes certified by Route091/093

G170/G171 distinguish cumulative from shell zero modes.

The cumulative two-variable Selberg kernel has
\[
K_N(X,Y)=\mathfrak S(N)+O_A(\log^{-A}N)
\]
above the promoted subpower boundary, and its completed integral gives the unique global major
\[
\mathfrak S(N)N+O_A(N/\log^A N).
\]

But a complete smooth high-high a,c shell has entire Mellin transforms and no cumulative Perron poles. Its zero mode is therefore
\[
\boxed{M_{0,\rm shell}=O_A(N/\log^A N).}
\]
Thus every complete shell in the Route088 fixed-power region is removable as a whole: zero + off-zero are both small. The singular-series main is supplied only by cumulative low-boundary completion and must not be double-counted against Route085.

## 4. Product endpoints certified by Route092

G172/G173 prove that complete product collars
\[
ab\le N/\log^K N\quad\text{or}\quad cd\le N/\log^K N
\]
are arbitrarily-logarithmically negligible for fixed sufficiently large K after exact full-side recombination. This includes the portions of the centered d=1 atom lying inside those product collars.

Consequently ordinary additive-product endpoints are no longer a serious obstruction. Fixed small factors are different: d=3 with c~N/3 has cd~N and is not an endpoint collar.

## 5. Honest remaining regions

After the certified deletions, the unresolved material is concentrated in:

1. **BC exponent-transition collars** where \(\max(E_1,E_2)\to1\) and the fixed power margin disappears;
2. **strict high-high complete shells** outside the BC polygon, especially the symmetric region \(\alpha=\gamma\ge17/33\);
3. **fixed/small-d packets**, whose first robust example after legal one-side recombination is
   \[
   (\log3)\sum_c\mu(c)\Lambda(N-3c)w(c/N);
   \]
4. the product-macroscopic **d=1 centered atom** and its coupling with the ordinary Goldbach minor.

Route090 proposes a family second-moment attack on item 2. G167/G168 show current post-Cauchy modern Kloosterman theorems do not give enough normalized saving. G169 shows standard averaged Chowla/Elliott is short by an entire lattice-length power factor.

## 5A. Current direct-reciprocal literature does not move the strict-high-high frontier

G178 independently audits Deng 1999, Gong–Jia, Fouvry–Michel/FKM, Korolev and Korolev–Shparlinski against the exact pre-Cauchy Route088 normalization. Deng gives the raw polygon, with m=max(alpha,gamma), n=min(alpha,gamma),
\[
n<m,\qquad 2m+n<2,\qquad 4m+6n<5.
\]
This can enlarge the raw Bettin–Chandee polygon only when n<1/2, hence only on the already-covered low-divisor/BV side. All audited prime-modulus power-saving polygons lie inside the BC polygon after restoring the outer modulus family, while general-modulus alternatives have only logarithmic strength. Therefore the genuine post-BV residual remains n>=1/2 outside BC. In particular the first symmetric complete-shell survivor remains immediately to the right of t=17/33.

G174/G175 likewise show Banks–Shparlinski 2026 multiple-Mobius sums are one cancellation dimension short of the Route090 diagonal-order second moment; G176/G177 find no complete SSW squarefree/smooth Kloosterman box, though G176 derives a restricted smooth arithmetic anatomy that is not a complete shell and hence does not alter this phase diagram.
## 6. Theorem-design rule

Any new proposed theorem should first be placed in this (alpha,gamma) diagram and must demonstrate one of:

- a fixed-power extension beyond \(14s+5m=17\) without destroying the two M枚bius signs before the gain appears;
- diagonal-order second-moment control for the short (b,d) family in strict high-high;
- a fixed-target treatment of the small-d / d=1 packets that is compatible with the unique Route085 cumulative major.

A theorem that only improves one-variable logarithmic pseudorandomness, target-averaged Chowla, fixed-modulus post-Cauchy Kloosterman sums, or an arithmetic sub-sector main does not move the certified frontier.

Goldbach remains open.

