# Parent Route 033 — weighted large-residue short-prime Type-II for rough semiprime moduli

Date: 2026-08-29

Status: **[proof reduction completed; independent hostile audit pending]**.  This route isolates and proves, modulo standard smooth dyadic/Mellin decompositions spelled out below, the analytic lemma `MP-AM` left open in Route032.  The key point is that the actual modulus support is much more rigid than the arbitrary-modulus setting of Assing--Blomer--Li (ABL): it is a rough balanced squarefree semiprime family.  This removes low-conductor characters and, after a support-adapted gcd split, reduces the only nonzero dispersion frequency to the published Bettin--Chandee trilinear Kloosterman-fraction theorem with arbitrary coefficient sequences.

This proposition concerns one localized short-prime convolution cell.  It is not a Goldbach proof by itself.

## 1. Proposition

Let `x` be large and
\[
Q\asymp x^{1/2},\qquad
Y:=\exp((\log x)^{1/10})\le S\le x^{1/100},\qquad
M\asymp x/S.
\]
Let `a` be a nonzero integer with `|a|\asymp x` (more generally `|a|<=x^(1+o(1))`).  Let
\[
\lambda_q,\qquad |\lambda_q|\le1,
\]
be supported on squarefree moduli
\[
q=pr\asymp Q,\qquad p,r\ge x^{1/4-\rho},\qquad (q,a)=1
\]
for a fixed sufficiently small `rho>0`.  Let `beta_s` be supported on primes in a smooth/fine interval `s~S`, with `|beta_s|<=1`, and let `alpha_m` be divisor-bounded on `m~M`.

Define the full centered kernel
\[
u_1(n;q)=1_{n\equiv1\pmod q}-\frac{1}{\phi(q)}1_{(n,q)=1}
\]
and
\[
\mathcal D_\lambda
=
\sum_q\lambda_q
\sum_{m,s}\alpha_m\beta_s\,
u_1(ms\bar a;q).
\tag{1}
\]
Then, after the usual smooth dyadic localization in `m,q` and the fine-cell localization in `s`, there is an absolute fixed `c>0` such that
\[
\boxed{
\mathcal D_\lambda
\ll x^{1-c}
+xS^{-1/4}(\log x)^C
}
\tag{WSP2}
\]
for some fixed `C`.  At the concrete endpoint `S<=x^(1/100)`, the Bettin--Chandee calculation permits any conservative `c<7/2000` before the ordinary `x^epsilon` bookkeeping; one may safely retain a smaller fixed value such as `c=1/5000`.

Because `S>=Y`, the second term is `O_A(x/log^A x)` for every fixed `A`.  Thus each medium-prime fine cell has a fixed power-saving arithmetic-semiprime-modulus discrepancy.

## 2. Replace `u_1` by ABL's high-conductor projector without error

Choose a fixed tiny `rho_0>0` with
\[
rho_0<1/4-rho
\]
and put `R=x^rho0`.  For a supported modulus `q=pr`, every nonprincipal character modulo `q` has conductor `p`, `r`, or `pr`, hence exceeds `R`.  Therefore
\[
\boxed{u_R(n;q)=u_1(n;q)}
\]
pointwise on the support of `lambda_q`.

This allows the exact centered-dispersion algebra of Drappeau/ABL to be used while retaining the full progression discrepancy.  There is no low-conductor remainder.

## 3. Cauchy and bounded arithmetic modulus weights

Following Drappeau Proposition 5.3 / ABL Section 4, Cauchy in the long variable gives
\[
|\mathcal D_\lambda|
\ll (\log x)^C M^{1/2}
(\mathcal S_1-2\Re\mathcal S_2+\mathcal S_3)^{1/2},
\tag{2}
\]
where every pair of modulus copies now carries
\[
\lambda_{q^{(1)}}\overline{\lambda_{q^{(2)}}}.
\]
All zero-frequency identities are stable under this bounded pair weight:

- `X_2=X_3` is a pairwise character-orthogonality identity;
- the generic `X_1-X_3` estimate is obtained after absolute values and a reciprocal-modulus sum, so `|lambda|<=1` is harmless.

The large-gcd bounds for `S_1` and its zero-frequency model are likewise absolute-value estimates and survive unchanged.

## 4. Support-adapted gcd split

Let
\[
K=S^{1/2}.
\]
Because the short variables are prime, their gcd is either `1` or the common short prime.  Thus `s_1=s_2` lies in the `n_0>K` tail.  Because each nontrivial divisor of a supported modulus is at least `x^(1/4-rho)>>K`, any two modulus copies with nontrivial common divisor lie in the `q_0>K` tail.

Drappeau's elementary bound, valid for every cutoff `K` in this range, gives variance
\[
\ll (\log x)^C MN^2K^{-1}
\]
for the large-gcd part (here `N=S`).  Inserting into (2),
\[
\boxed{
\mathcal D_{\lambda,\mathrm{large\ gcd}}
\ll xK^{-1/2}(\log x)^C
=xS^{-1/4}(\log x)^C.
}
\tag{3}
\]

Hence in the main region
\[
\boxed{q_0=n_0=1,\qquad s_1\ne s_2,\qquad (q^{(1)},q^{(2)})=1.}
\tag{4}
\]
For `q_0=1`, the generic zero-frequency difference is actually exact:
\[
X_1-X_3\propto u_R(s_1\bar{s_2};1)=0.
\]
Thus the main small-gcd region has no residual zero-frequency obstruction.

## 5. Keep `(q,a)=1` inside the arbitrary modulus coefficient

ABL expands `(q_1q_2,a)=1` by Möbius inversion only because its original modulus coefficient is the smooth cutoff `gamma(q)`.  In (1), define from the outset
\[
\lambda_q=0\quad\text{unless }(q,a)=1.
\]
The Cauchy pair weight therefore already enforces `(q_1q_2,a)=1`.  No algebraic step requires replacing that support condition by Möbius factors; the inverses in the congruence/Poisson formula are valid on the support itself.

Thus the weighted proof may retain the original coprimality and omit ABL's auxiliary `delta_1,delta_2|a`.  This is a proof reorganization, not a new estimate: after the point where ABL introduces those factors, simply keep the coprimality restriction attached to the arbitrary `q_j` coefficients.

In the present application also `a_2=c=1`, so no residue-class splitting modulo an auxiliary small modulus is required.

## 6. Large reflected residue: use the ABL phase decomposition

One must **not** use Drappeau's old small-`a` Taylor approximation.  ABL's large-shift phase identity is the relevant one.  With `q_0=n_0=a_2=1` and no `delta_j`, their Poisson residue identity becomes
\[
\frac{\mu}{q_1q_2}
\equiv
\frac{a}{q_1q_2s_1}
+a(s_1-s_2)\frac{\overline{q_1s_2}}{s_1q_2}
-a\,\overline{q_1q_2s_1}
\pmod1.
\tag{5}
\]
The last term has denominator `1` and therefore contributes a trivial exponential.  ABL handles the first term by partial summation: over the Poisson range `|h|<=H`,
\[
H\asymp Q^2/M\asymp S,
\]
and removing the first exponential costs only
\[
x^{o(1)}(1+|a|/x)=x^{o(1)}.
\]
This is precisely why the argument remains valid for the Goldbach-sized residue `a~x`.

The remaining phase is
\[
\boxed{
e\!\left(a h(s_1-s_2)rac{\overline{q_1s_2}}{s_1q_2}\right).
}
\tag{6}
\]

## 7. Bettin--Chandee map

Fix distinct short primes `s_1,s_2`.  Put
\[
A_{BC}\asymp H\asymp S,
\quad
M_{BC}\asymp s_2Q\asymp SQ,
\quad
N_{BC}\asymp s_1Q\asymp SQ,
\]
and identify
\[
a_{BC}=h,\qquad
m_{BC}=s_2q_1,\qquad
n_{BC}=s_1q_2,\qquad
\vartheta=a(s_1-s_2).
\]
By (4) and the size separation between short primes and modulus prime factors,
\[
(m_{BC},n_{BC})=1.
\]
The published Bettin--Chandee theorem applies to **arbitrary complex coefficient sequences**, so the two denominator coefficients may contain:

- the arithmetic factors `lambda_{q_1}`, `overline{lambda_{q_2}}`;
- the smooth dyadic cutoff in `q_j`;
- harmless unit phases from partial summation / Mellin inversion.

The Poisson Fourier factor couples `q_1q_2` through a smooth function `F(xi q_1q_2)`.  Mellin inversion on a compact dyadic product box writes it as a rapidly convergent integral of separated factors `q_1^{it}q_2^{it}`.  These have modulus one and are absorbed into the two BC coefficient sequences.  Repeated integration by parts makes the large-`|t|` tail smaller than any power of `log x`, so this costs no power of `x`.

The large phase factor in Bettin--Chandee is harmless:
\[
1+\frac{|\vartheta|A_{BC}}{M_{BC}N_{BC}}
\ll
1+\frac{x\,S\,S}{S^2Q^2}
\ll1.
\tag{7}
\]

For fixed `s_1,s_2`, using only the crude `L^2` norms `||lambda||_2<=Q^(1/2)` and `||nu_h||_2<=S^(1/2)`, the two BC terms have x-exponents
\[
e_1(\nu)=\frac{39}{40}+\frac95\nu,
\qquad
e_2(\nu)=\frac{15}{16}+\frac{15}{8}\nu,
\tag{8}
\]
where `S=x^nu` (with `nu=o(1)` allowed).

## 8. Restore short copies and Poisson normalization

There are at most `S^2` ordered pairs `(s_1,s_2)`.  ABL Fourier inversion contributes
\[
\frac{M}{Q^2}\asymp S^{-1}.
\]
Therefore the two small-gcd nonzero-frequency variance exponents are
\[
e_1(\nu)+\nu,\qquad e_2(\nu)+\nu.
\]
The natural variance scale is
\[
MN^2=xS=x^{1+\nu}.
\]
Hence a power saving is obtained whenever `e_i(nu)<1`.  The first BC term is limiting:
\[
\nu<1/72.
\]
At the Route032 endpoint `nu<=1/100`,
\[
e_1(1/100)=0.993,
\]
so the variance gains the fixed power
\[
x^{-7/1000+o(1)}.
\tag{9}
\]
The second term has a much larger margin.

Returning through (2) halves the exponent saving:
\[
\boxed{
\mathcal D_{\lambda,\mathrm{small\ gcd}}
\ll x^{1-7/2000+o(1)}.
}
\tag{10}
\]
Allowing all smoothing, Mellin, divisor and dyadic losses, any smaller fixed exponent (for example `1/5000`) is safe.

For sub-power `S` near the lower endpoint `Y`, the BC saving is larger, while the large-gcd bound (3) is still super-logarithmically small.  Thus the estimate is uniform over the entire medium-prime range.

## 9. Consequence for Route032

Equation (WSP2) verifies the analytic lemma `MP-AM` for each separable medium-prime fine cell, subject to independent checking of the proof reorganization in Sections 3--8.  Combining with Route032's already proved gap-sifted exceptional bound and repeated-fine-cell bound yields
\[
\boxed{
\text{the hostile fixed }j=5\text{ balanced-semiprime cell is }o(x/\log x).
}
\tag{11}
\]
Indeed the medium-prime cells have a fixed power saving (polylogarithmically many cells), while all nonextractable/fine-collision cells are already `o(x/log x)` absolutely.

This removes the **specific fixed-j direct-theorem-interface obstruction** of Route025 if the independent audit confirms the weighted proof.  It does not control every Heath--Brown layer, every modulus-factor geometry, or the full Route006 signed high-divisor aggregate; Goldbach remains open.

## 10. Items for hostile audit

1. Verify that keeping `(q,a)=1` inside `lambda_q` introduces no hidden need for ABL's `delta_1,delta_2` later in the phase algebra.
2. Verify large-gcd bound (3) uniformly for the sub-power cutoff `K=S^(1/2)`.
3. Check `X_1-X_3=0` on the `q_0=1` main region with the exact definition of `u_R(.;1)`.
4. Check the ABL partial-summation removal of the first term in (5) for `a~x` after bounded `lambda` insertion.
5. Verify Mellin separation of the smooth `q_1q_2` coupling and the resulting BC coefficient norms.
6. Check all coprimalities in the BC map, especially cross-divisibility `s_1|q_1/q_2` (excluded by the prime-size separation).
7. Restore all `x^epsilon` parameters with a concrete reserve below the `7/1000` variance margin.
8. Verify that the fine-cell prime coefficient and the long coefficient are genuinely separable as asserted in Route032.
