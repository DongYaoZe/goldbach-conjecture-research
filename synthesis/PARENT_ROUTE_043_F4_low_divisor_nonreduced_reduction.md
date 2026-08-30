# Parent Route 043 — nonreduced-residue reduction for the F4 low-divisor side

Date: 2026-08-29

Status: **[candidate proved analytic-discrepancy reduction; explicit local main-term summation still to be written]**.

## 1. Context

Route041 decomposes the stable pure-F4 high-divisor contribution into a shifted-prime F4 correlation plus
\[
L_4(N;\alpha)
:=
-\sum_{d\le\alpha}\mu(d)\log d
 \sum_{m<N\atop d\mid m}\mu^2(m)F_4(N-m),
\qquad
\alpha=\frac{\sqrt N}{(\log N)^L}.
\tag{1}
\]
Route042 proves arbitrary-log average distribution for localized F4 cells in **reduced** residues for every modulus
\[
q\le \sqrt x/(\log x)^B.
\]
The remaining issue in (1) is that after expanding `mu^2`, the residue `N mod q` need not be reduced.

This route shows that nonreduced residues do not create a new analytic square-root barrier: they reduce to reduced-residue `tau_j(g\cdot)` sequences with divisor-bounded local Euler factors.

## 2. Expand the squarefree restriction

Use
\[
\mu^2(m)=\sum_{b^2\mid m}\mu(b).
\]
Then the inner progression in (1) has modulus
\[
q=[d,b^2]
\tag{2}
\]
and residue `N mod q`.

Fix a large polylogarithmic cutoff
\[
B_0=(\log N)^C.
\]
For `b\le B_0`,
\[
q\le d b^2
\le \frac{\sqrt N}{(\log N)^{L-2C}}.
\tag{3}
\]
Thus choosing `L` larger than `2C` plus the Route042 logarithmic slack places every such modulus in the root-minus-log range.

For fixed `b`, the map from squarefree `d` to `[d,b^2]` has multiplicity at most `2^{\omega(b)}\le\tau(b)`: outside primes dividing `b` the lcm determines `d` uniquely, while at a prime dividing `b` the squarefree `d` may contain that prime or not. Since `b` is polylogarithmic, summing this multiplicity and the outer `log d` weight costs only a fixed power of `log N`.

## 3. Natural main term for a nonreduced residue

For an arbitrary pair `(a,q)`, put
\[
g=(a,q),\qquad q=gq',\qquad a=ga'.
\]
If `n\equiv a (mod q)`, then
\[
(n,q)=g
\]
**provided one restricts to the exact gcd stratum** `gcd(n,q)=g`; equivalently, after the standard gcd partition of the progression, write `n=gr`, so
\[
(r,q')=1,\qquad r\equiv a'\pmod{q'}.
\tag{4}
\]
General nonreduced progressions are the disjoint union of these exact gcd strata; primes for which `q|a` are included by the corresponding full-exponent stratum.

For the complete divisor functions, the natural local mean in one stratum is therefore
\[
\frac1{\varphi(q')}
\sum_{r\le x/g\atop(r,q')=1}\tau_j(gr).
\tag{5}
\]
The same definition, after partial summation and the fixed linear combination
\[
F_4(n)=\log n\left(\frac14\tau_4(n)-\tau_3(n)+\frac32\tau_2(n)-1\right),
\tag{6}
\]
gives the nonreduced F4 main term.

## 4. Local Euler factors do not change the distribution class

For fixed `j\le4`, define
\[
h_{g,j}(r)=\tau_j(gr).
\]
For a Dirichlet character `chi` with `(r,q')=1`, its Dirichlet series factors as
\[
\sum_{r\ge1}\frac{\tau_j(gr)\chi(r)}{r^s}
=L(s,\chi)^j P_{g,j}(s,\chi),
\tag{7}
\]
where `P_{g,j}` is a finite Euler product over primes dividing `g`.  On every fixed half-plane used in the classical divisor-function large-sieve / hyperbola argument,
\[
|P_{g,j}|+|P'_{g,j}|
\ll_j \tau_C(g)(\log(2g))^C
\tag{8}
\]
for a fixed `C=C(j)`.

Equivalently, coefficientwise, `h_{g,j}` is a finite local modification of `tau_j`; after dyadic decomposition it is a fixed finite sum of the same divisor-convolution cells as Route042 with divisor-bounded coefficients.  Therefore the proof of Route042 (Maynard individual DoubleDivisor in the unbalanced range, multiplicative large sieve in the 2+2 range) is stable under the replacement `tau_j(r) -> tau_j(gr)`, at cost `tau_C(g) log^C(2g)`.

Moreover the reduced modulus satisfies
\[
q'=q/g
\le \frac{\sqrt x}{g(\log x)^B}
\le \frac{\sqrt{x/g}}{(\log x)^B},
\tag{9}
\]
so division by the gcd moves the progression **deeper**, not closer, to the square-root boundary for the new length `x/g`.

Summing over possible gcd strata costs only iterated-log factors because, for fixed `N`,
\[
\sum_{g\mid N}\frac{\tau_C(g)}g
\le \prod_{p\mid N}\left(1+O_C(p^{-1})+O_C(p^{-2})+\cdots\right)
\ll_C (\log\log N)^{O_C(1)}.
\tag{10}
\]
This is absorbed by the arbitrary logarithmic saving in Route042.

Hence the **nonreduced F4 discrepancy** for all `q\le sqrt(x)/log^B x` also has arbitrary log saving, relative to the exact gcd-stratified local mean (5).

## 5. The `b>B_0` tail

For `b>B_0`, retain the original form rather than forming a large AP modulus.  One must **not** apply Shiu directly to the shifted product `tau_C(m)F_4(N-m)`.  Instead use Cauchy on the progression `b^2|m`:
\[
\sum_{m<N\atop b^2\mid m}
\tau_C(m)F_4(N-m)
\le
\left(\sum_{m<N\atop b^2\mid m}\tau_C(m)^2\right)^{1/2}
\left(\sum_{n<N\atop n\equiv N\,({\rm mod}\ b^2)}F_4(n)^2\right)^{1/2}.
\tag{11}
\]
For fixed divisor powers,
\[
\tau_C(n)^2\ll_C \tau_{C_1}(n),
\qquad
F_4(n)^2\ll (\log N)^2\tau_{C_2}(n)
\]
for fixed `C_1,C_2`.  Standard divisor-function progression upper bounds (with the same gcd/dilation reduction as in Section 4 for a nonreduced residue) therefore give
\[
\sum_{m<N\atop b^2\mid m}\tau_C(m)^2
\ll \frac{N(\log N)^{C_3}}{b^2},
\qquad
\sum_{n<N\atop n\equiv N\,({\rm mod}\ b^2)}F_4(n)^2
\ll \frac{N(\log N)^{C_4}}{b^2}+N^{o(1)}.
\tag{12}
\]
Hence
\[
(11)\ll \frac{N(\log N)^{C_5}}{b^2}+N^{1/2+o(1)},
\]
and after the harmless outer divisor/log weights,
\[
\sum_{b>B_0}|\mu(b)|\,(11)
\ll \frac{N(\log N)^{C_6}}{B_0}+N^{1/2+o(1)}.
\tag{13}
\]
Taking the exponent `C` in `B_0=(\log N)^C` sufficiently large makes the tail `O_A(N/log^A N)` after all fixed outer logarithmic/divisor losses.

## 6. Consequence

The low-divisor F4 term (1) can now be decomposed as
\[
\boxed{
L_4(N;\alpha)
=\mathcal M_{F4,\le\alpha}(N)
+O_A\left(\frac{N}{(\log N)^A}\right),
}
\tag{13}
\]
where `\mathcal M_{F4,\le\alpha}(N)` is an explicit finite sum of the gcd-stratified reduced-residue means (5), with the `mu(d)log d mu(b)` coefficients coming from (1)-(2).

Thus **the low-divisor side has no remaining analytic distribution theorem gap**.  What is still missing is algebraic/Euler-product simplification of the explicit local main term `\mathcal M_{F4,\le\alpha}` and its combination with the other HB effective-factor main terms.

The genuinely new analytic obstacle remains the root-endpoint / complementary side identified by G62 and Route041, in particular the fixed-reflection higher-Titchmarsh-type term and the localized four-effective-factor discrepancy at root-adjacent moduli.

## 7. Scope warning

Equation (13) does **not** assert that the explicit main term is small or has favorable sign.  It only removes the possibility that the low-divisor F4 side requires a new beyond-BV theorem.  The main term must be retained when recombining all HB effective-factor layers.

No Lean/lake command is used.
