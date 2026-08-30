# G170 RESULT — exact Route088 zero-mode recombination audit

Research date: 2026-08-29

## Verdict

**PASS, with one boundary-normalization qualification that must remain explicit.**

The arithmetic and analytic core of Route091 survives independent hostile audit.  For every sufficiently large even target `N`, let
\[
L=\log N,\qquad \ell=\log\log(3N),\qquad
\alpha_0=\exp(\ell^3).
\]
Define
\[
K_N(X,Y)=
\sum_{\substack{a\le X,\ c\le Y\\(a,c)\mid N}}
\frac{\mu(a)\mu(c)}{[a,c]}
\log\frac Xa\log\frac Yc .
\]
Then the needed statement is a **new two-variable coefficient lemma**, not literally G106/G116 in renamed coordinates:
\[
\boxed{
K_N(X,Y)=\mathfrak S(N)
+O\!\left(L^C e^{-c\sqrt{\log X}}+L^C e^{-c\sqrt{\log Y}}\right)
}
\tag{G170.1}
\]
for `alpha_0 <= X,Y <= N`, with absolute `c>0` and some fixed `C`; in particular, for every fixed `A`,
\[
K_N(X,Y)=\mathfrak S(N)+O_A(L^{-A}).
\tag{G170.2}
\]
The proof is an iterated logarithmic Perron shift using exactly the zeta zero-free-region technology already certified in G106, but with a genuinely coupled two-variable Euler factor.

The complete sharp continuous Poisson zero-mode normalization is
\[
M_0^{\rm sharp}(N)
=
\int_0^N K_N(N-y,y)\,dy,
\tag{G170.3}
\]
and
\[
\boxed{
M_0^{\rm sharp}(N)
=
\mathfrak S(N)N+O_A(NL^{-A}).
}
\tag{G170.4}
\]
The additive endpoint collars have width `alpha_0=N^{o(1)}` and contribute only `O(alpha_0 L^5)=O_A(NL^{-A})` by a crude absolute lcm-kernel bound; no fixed-share hypothesis is needed for the zero-mode evaluation.

For a **legal smooth factor partition**, the zero modes sum linearly to the corresponding global continuous zero-mode functional.  One must, however, isolate the `d=1` centered atom and keep the first `b,d` boundary charts honest.  A smooth extension between integer points near `b=1` or `d=1` is not literally canonical: changing it changes `h=0` and the complementary `h!=0` modes separately.  The resulting compact boundary correctors have **no double Perron residue** (one logarithmic cutoff pole is absent, while the relevant `1/zeta` zero remains), so they are `O_A(NL^{-A})` after the same zero-free shift, plus the subpower additive endpoint collar.  Thus the partition-level main is invariant at the required arbitrary-log precision, but one may not claim exact invariance of `h=0` under an arbitrary off-lattice smooth extension without carrying this boundary corrector.

Consequently the requested global partition statement is valid in the correct normalized form:
\[
\boxed{
\sum_{\text{all legal smooth }d>1\text{ boxes}}M_{0,\mathrm{box}}(N)
=
\mathfrak S(N)N+O_A(NL^{-A}).
}
\tag{G170.5}
\]
Here “legal” means: the discrete `d=1` atom is not smeared into a macroscopic box; the smooth weights form a complete partition on the positive integer factor support; and any continuous first-chart extension used for Poisson is retained as an explicit boundary corrector rather than silently discarded.

Finally, this main is **exactly the already-known ordinary Goldbach major**, not a new major.  The Route086 `d=1` term is separately
\[
\mathfrak S(N)C_\mu(N),
\]
whose major-arc part is `O_A(NL^{-A})` by Route085/G151.  Therefore Route088's certified fixed-compact off-zero root/interior boxes can now be removed from the residual coupled minor **provided their local zero modes remain in the common global major ledger until all boxes are recombined**.  One still may not delete a root box's `h=0` term sectorwise.  After full zero-mode recombination, the ordinary `mathfrak S(N)N` cancels against the Route085 ordinary major/low-side bookkeeping, leaving the uncovered off-zero transition/end/high-high boxes and the centered `d=1` minor atom as genuine unresolved pieces.

This is bookkeeping progress, not a proof of Goldbach.

---

## 1. Exact starting identity and Poisson zero mode

The coefficient identity
\[
\Lambda=\mu*\log
\]
is exact, with `log 1=0`.  Therefore
\[
\boxed{
r_\Lambda(N)
=
\sum_{ab+cd=N}\mu(a)\mu(c)\log b\log d .
}
\tag{1.1}
\]
Calling this the `d>1` identity is harmless because the `d=1` summand is identically zero.  Likewise `b=1` is identically zero.

Fix `a,c` with nonzero Möbius weight, and put
\[
g=(a,c),\qquad a=ga_0,\quad c=gc_0.
\]
Then `a,c` are squarefree.  Hence `g,a_0,c_0` are pairwise coprime and
\[
\mu(a)\mu(c)=\mu(a_0)\mu(c_0).
\tag{1.2}
\]
The equation is soluble only if `g|N`; writing `N=gN_0` gives
\[
a_0b+c_0d=N_0,
\qquad
 d\equiv N_0\overline{c_0}\pmod{a_0}.
\tag{1.3}
\]
For a smooth local box weight, Poisson summation in `d` gives
\[
\sum_{d\equiv r\ (a_0)}F(d)
=
\frac1{a_0}\sum_{h\in\mathbb Z}
\widehat F(h/a_0)e(hr/a_0)
\tag{1.4}
\]
(up to the harmless Fourier-sign convention).  Thus the exact `h=0` contribution of the box is
\[
\boxed{
M_{0,\mathrm{box}}(a,c)
=
\mu(a)\mu(c)\frac ga
\int F_{a,c}(u)\,du.
}
\tag{1.5}
\]
There is **no** `1/phi(a_0)` density.  The density is exactly
\[
\frac1{a_0}=\frac ga.
\tag{1.6}
\]
This agrees independently with Bettin--Chandee Corollary c1, whose determinant main carries
\[
\frac{(n_1,n_2)}{n_1n_2}
\]
under the exact solvability condition `(n_1,n_2)|Delta`.

If the smooth factor weights are denoted schematically by `W_A,W_B,W_C,W_D`, summing (1.5) over a complete partition is linear.  The `A,C` partitions sum exactly at the discrete `a,c`.  The `B,D` partitions sum inside the Poisson integral.  Hence no local main may be discarded: the global zero mode is obtained only after summing all charts (plus any first-chart boundary corrector specified below).

---

## 2. Product coordinate and the cumulative kernel

After summing the partition weights, the sharp positive-region zero mode for fixed `a,c` is
\[
\mu(a)\mu(c)\frac ga
\int_{\substack{d\ge1\\b=(N-cd)/a\ge1}}
\log\frac{N-cd}{a}\,\log d\,dd.
\tag{2.1}
\]
Set
\[
y=cd,\qquad x=N-y=ab.
\]
Then `dd=dy/c` and
\[
\frac ga\,dd=rac g{ac}\,dy=rac{dy}{[a,c]}.
\tag{2.2}
\]
The positivity constraints are exactly
\[
c\le y,\qquad a\le N-y.
\tag{2.3}
\]
Therefore
\[
M_0^{\rm sharp}(N)
=
\int_0^N
\sum_{\substack{a\le N-y,\ c\le y\\(a,c)\mid N}}
\frac{\mu(a)\mu(c)}{[a,c]}
\log\frac{N-y}{a}
\log\frac yc\,dy,
\tag{2.4}
\]
which is exactly (G170.3).

This derivation includes every nonprimitive pair.  Pairs with `(a,c)=g>1` are not an error term; they are part of the main and are allowed exactly when `g|N`.

---

## 3. Why G106/G116 are not literally enough

G106/G116/Route064 control one-variable coefficient families such as
\[
\sum_{\substack{d\le R\\(d,N)=1}}
\frac{\mu(d)}{\phi(d)}\log(R/d)
\]
and closely related one-dimensional kernels.  The present coefficient is instead
\[
\frac{\mu(a)\mu(c)}{[a,c]}
\mathbf 1_{(a,c)\mid N},
\tag{3.1}
\]
which couples two divisor variables through both the lcm and the target-dependent gcd condition.

Thus Route091 cannot be promoted by saying “apply G106 twice.”  What is required is a new two-variable coefficient lemma.  It does not require a new zero-free region or a new deep theorem, but it does require a separate Euler product and an iterated contour argument with uniform target-prime factors.

---

## 4. Exact rational local factors

Introduce
\[
F_N(s,t)
=
\sum_{\substack{a,c\ge1\\(a,c)\mid N}}
\frac{\mu(a)\mu(c)}{[a,c]a^s c^t}.
\tag{4.1}
\]
For `Re s,Re t>0` this is absolutely convergent.  Möbius support restricts each local exponent to `0` or `1`.

### 4.1 Prime `p` not dividing `N`

The state `p|a` and `p|c` is forbidden because then `p|(a,c)` but `p` does not divide `N`.  Hence the exact rational factor is
\[
\boxed{
F_{N,p}(s,t)=1-p^{-1-s}-p^{-1-t}.
}
\tag{4.2}
\]

### 4.2 Prime `p` dividing `N`

All four squarefree states are allowed.  The double state has sign `mu(p)^2=+1` and `[p,p]=p`, so
\[
\boxed{
F_{N,p}(s,t)
=1-p^{-1-s}-p^{-1-t}+p^{-1-s-t}.
}
\tag{4.3}
\]
This depends only on whether `p|N`, not on `v_p(N)`.  Therefore prime powers dividing `N` do not produce any new local factor.  This is exactly what squarefree Möbius support requires.

Factor
\[
F_N(s,t)
=
\zeta(1+s)^{-1}\zeta(1+t)^{-1}H_N(s,t).
\tag{4.4}
\]
With `u=p^{-1-s}`, `v=p^{-1-t}`, the local correction is
\[
H_{N,p}(s,t)=
\begin{cases}
\displaystyle\frac{1-u-v}{(1-u)(1-v)},&p\nmid N,\\[8pt]
\displaystyle\frac{1-u-v+p^{-1-s-t}}{(1-u)(1-v)},&p\mid N.
\end{cases}
\tag{4.5}
\]
For `p\nmid N`,
\[
H_{N,p}-1=-\frac{uv}{(1-u)(1-v)}
=O(p^{-2+2\delta})
\tag{4.6}
\]
uniformly on `Re s,Re t>=-delta`, `delta<1/4`.  For `p|N`,
\[
H_{N,p}-1
=
\frac{(1-1/p)p^{-1-s-t}}{(1-u)(1-v)}
=O(p^{-1+2\delta}).
\tag{4.7}
\]
The generic product is absolutely convergent in a fixed neighborhood of `(0,0)`.  For target primes, the same product-constraint argument used in G106 gives only a poly-`ell` loss when `delta ell=O(1)`.  Fixed derivatives are also poly-`ell`; there is no hidden exponential-in-`omega(N)` loss.

### 4.3 Residue at the origin

At `s=t=0`, if `p\nmid N`,
\[
H_{N,p}(0,0)
=
\frac{1-2/p}{(1-1/p)^2}
=1-\frac1{(p-1)^2}.
\tag{4.8}
\]
If `p|N`,
\[
H_{N,p}(0,0)=\frac{1-1/p}{(1-1/p)^2}=rac p{p-1}.
\tag{4.9}
\]
For even `N`, the `p=2` factor is therefore exactly `2`.  For an odd `p|N`, relative to the generic factor the multiplier is
\[
\frac{p/(p-1)}{1-1/(p-1)^2}
=rac{p-1}{p-2}.
\tag{4.10}
\]
Thus
\[
\boxed{
H_N(0,0)
=2\prod_{p>2}\left(1-\frac1{(p-1)^2}\right)
\prod_{\substack{p\mid N\\p>2}}\frac{p-1}{p-2}
=\mathfrak S(N).
}
\tag{4.11}
\]
For odd `N`, the generic `p=2` factor is zero, as it should be.  No parity factor has been lost.

A modest independent computation of finite `K_N(R,R)` values was also made for `N=30,210,1000`; as `R` increased from `100` to `1500`, the values moved toward the corresponding finite-prime approximation to (4.11).  This was only a sanity check, not part of the proof.

---

## 5. The two-variable Perron lemma

The logarithmic kernel has the exact Mellin inversion
\[
\log_+(x)
=\frac1{2\pi i}\int_{(\sigma)}\frac{x^s}{s^2}\,ds,
\qquad \sigma>0,
\tag{5.1}
\]
where `log_+(x)=max(log x,0)`.  The value at `x=1` is `0`, so there is no half-weight endpoint ambiguity.

For `sigma_X=1/log X` and `sigma_Y=1/log Y`, absolute convergence on the two right lines gives
\[
K_N(X,Y)
=
\frac1{(2\pi i)^2}
\int_{(\sigma_X)}\int_{(\sigma_Y)}
F_N(s,t)\frac{X^sY^t}{s^2t^2}\,dt\,ds.
\tag{5.2}
\]
The useful way to shift this is **sequentially**, not by asserting an unproved two-dimensional rectangle theorem.

### 5.1 Shift the `s` contour

Take
\[
T_X=\exp(c_0\sqrt{\log X}),
\qquad
\delta_X=\frac{c_1}{\log T_X}\asymp\frac1{\sqrt{\log X}},
\tag{5.3}
\]
inside the classical zero-free region for `zeta(1+s)`.  Truncate the right line at `|Im s|<=T_X`; because of `1/s^2`, the omitted tail costs only a polylogarithmic factor times `T_X^{-1}`.  Move the finite contour to `Re s=-delta_X`.

There is a single crossed pole of the integrand at `s=0`, coming from
\[
\frac{\zeta(1+s)^{-1}}{s^2}
=\frac1s+O(1).
\tag{5.4}
\]
Its residue is
\[
\zeta(1+t)^{-1}H_N(0,t)\frac{Y^t}{t^2}.
\tag{5.5}
\]
There is no other pole because the chosen rectangle is zeta-zero-free.  On the left side,
\[
X^{-\delta_X}=e^{-c\sqrt{\log X}},
\tag{5.6}
\]
while `1/zeta(1+s)`, `H_N(s,t)`, horizontal sides, and target-prime factors cost only powers of `L` and `ell`.  The right-line `t` integral is absolutely integrable because `1/t^2` and `Re t=sigma_Y>0` give an integral of size `O(log Y)` after crude bounds.

Hence
\[
K_N(X,Y)
=
\frac1{2\pi i}\int_{(\sigma_Y)}
\zeta(1+t)^{-1}H_N(0,t)rac{Y^t}{t^2}\,dt
+O\!\left(L^C e^{-c\sqrt{\log X}}\right).
\tag{5.7}
\]

### 5.2 Shift the `t` contour

Apply the same argument to the one-variable function
\[
\zeta(1+t)^{-1}H_N(0,t).
\tag{5.8}
\]
Its only crossed residue at `t=0` is
\[
H_N(0,0)=\mathfrak S(N).
\tag{5.9}
\]
Therefore
\[
K_N(X,Y)
=
\mathfrak S(N)
+O\!\left(L^C e^{-c\sqrt{\log X}}
+L^C e^{-c\sqrt{\log Y}}\right),
\tag{5.10}
\]
which proves (G170.1).

At the promoted cutoff `X,Y>=alpha_0`,
\[
\sqrt{\log\alpha_0}=\ell^{3/2},
\]
so
\[
L^C e^{-c\ell^{3/2}}
=\exp(C\ell-c\ell^{3/2})
=O_A(L^{-A})
\tag{5.11}
\]
for every fixed `A`.  This is exactly the same scale separation exploited in G106, now after a genuinely two-variable Euler-product calculation.

---

## 6. Archimedean recombination and additive endpoints

On the central interval
\[
\alpha_0\le y\le N-\alpha_0,
\]
(G170.2) gives
\[
K_N(N-y,y)=\mathfrak S(N)+O_A(L^{-A}).
\tag{6.1}
\]
Integrating yields the expected central mass.

For the endpoint collars, no cancellation theorem is needed.  Ignoring the solvability restriction and signs,
\[
|K_N(X,Y)|
\le
(\log X)(\log Y)
\sum_{a\le X,c\le Y}\frac{(a,c)}{ac}.
\tag{6.2}
\]
Use
\[
(a,c)=\sum_{r\mid a,c}\phi(r).
\]
Then
\[
\sum_{a\le X,c\le Y}\frac{(a,c)}{ac}
\le
\sum_{r\le\min(X,Y)}\frac{\phi(r)}{r^2}
H_{\lfloor X/r\rfloor}H_{\lfloor Y/r\rfloor}
\ll L^3.
\tag{6.3}
\]
Thus, uniformly for `1<=X,Y<=N`,
\[
\boxed{|K_N(X,Y)|\ll L^5.}
\tag{6.4}
\]
The two endpoint collars therefore contribute
\[
O(\alpha_0L^5)=O_A(NL^{-A}).
\tag{6.5}
\]
Also `mathfrak S(N)\ll\ell`, so replacing the central interval length `N-2alpha_0` by `N` costs only `O(alpha_0 ell)`, again arbitrary-log negligible.  This proves (G170.4).

This endpoint statement is about **zero modes only**.  It does not certify the Route088 off-zero endpoint/transition boxes; G165/G166 correctly left those open.

---

## 7. Smooth partition and the first-chart qualification

For macroscopic factor boxes, there is no issue: if the smooth weights form a partition of unity on the real interpolation region used by Poisson, linearity gives
\[
\sum_{\rm boxes}M_{0,\rm box}=M_0^{\rm global}
\tag{7.1}
\]
exactly.

There is, however, a real bookkeeping trap at the first `b` or `d` chart.  The original sum only samples positive integers.  A smooth function can be changed freely between integer points near `1` without changing the discrete identity, but such a change does alter its Poisson `h=0` integral.  The compensating alteration sits in the `h!=0` modes.  Therefore the phrase “the zero mode is exactly independent of the smooth extension” would be false.

This does **not** change the global major at the precision needed here.  Let a first-chart correction be represented by a fixed smooth function `q(d)` supported in a compact interval around `d=1` and vanishing at the sampled integer points as required.  In product coordinates its zero-mode correction contains a smooth local shell in `c/y`, not the cumulative factor `log(y/c)_+`.  Mellin inversion therefore inserts a holomorphic Mellin transform instead of the `1/t^2` pole.  The arithmetic factor still contains
\[
\zeta(1+t)^{-1},
\]
which vanishes at `t=0`.  Hence **there is no `t=0` residue**.  Shifting the `t` contour through the same zero-free rectangle gives exponential/logarithmic decay on the central additive range.  The remaining additive endpoint collar has subpower width and is covered by a crude bound as in Section 6.  The same argument applies to a `b` first-chart correction by symmetry.

Thus all legal first-chart choices differ by
\[
O_A(NL^{-A}).
\tag{7.2}
\]
This is the correct invariant statement.  It is stronger and safer than pretending the local `h=0` decomposition is canonical under arbitrary off-lattice smoothing.

The `d=1` **centered atom is not such a smooth correction**.  It must remain discrete and separate.

---

## 8. `d=1`, `b=1`, prime powers, and primitive bookkeeping

### 8.1 Ordinary `d=1`

In (1.1), `log d=0`, so ordinary `d=1` contributes exactly zero.

### 8.2 Centered Route086 `d=1`

Route086 replaces the second logarithmic coefficient by
\[
G_N(1)=\mathfrak S(N),\qquad G_N(d)=\log d\quad(d>1).
\]
The discrete `d=1` term is exactly
\[
\begin{aligned}
&\mathfrak S(N)
\sum_{ab+c=N}\mu(a)\mu(c)\log b\\
&\qquad=
\mathfrak S(N)
\sum_{c<N}\Lambda(N-c)\mu(c)
=
\boxed{\mathfrak S(N)C_\mu(N)}.
\end{aligned}
\tag{8.1}
\]
Route085/G151 shows its major-arc part is `O_A(NL^{-A})`; its minor part is an unresolved component of the coupled minor and must not be absorbed into the ordinary zero-mode main.

### 8.3 `b=1`

The first factor is always `log b`, so `b=1` is exactly zero even in the centered coordinate.

### 8.4 Proper prime powers

The theorem above is for the exact von-Mangoldt convolution.  Proper prime powers are not a defect of the zero-mode calculation.  When comparing Route085's squarefree-selected physical convolution with `r_Lambda`, G151 records
\[
O(N^{1/2}L^2),
\tag{8.2}
\]
which is `O_A(NL^{-A})` for every fixed `A`.  When transferring from von Mangoldt positivity to literal prime-prime representations, G07 gives an even smaller-order proper-prime-power contamination of the same harmless asymptotic type.  These corrections are downstream and do not alter (4.11).

### 8.5 Primitive/nonprimitive

No primitive reduction is needed for the main.  Every squarefree pair `(a,c)` with `(a,c)|N` is retained.  The local target-prime factor (4.9) is precisely the contribution of those nonprimitive double-divisible states.  Deleting them would destroy the singular series.

---

## 9. Recombination with Route085/G151

Route086 is the exact identity
\[
T_N=r_\Lambda(N)+\mathfrak S(N)C_\mu(N)
=
\sum_{ab+cd=N}\mu(a)\mu(c)\log b\,G_N(d).
\tag{9.1}
\]
Route085/G151 already gives
\[
T_N
=
\mathfrak S(N)N
+\mathcal R_{\rm cent,\mathfrak m}(N)
+O_A(NL^{-A}),
\tag{9.2}
\]
where
\[
\mathcal R_{\rm cent,\mathfrak m}(N)
=r_{\mathfrak m}(N)
+\mathfrak S(N)C_{\mu,\mathfrak m}(N).
\tag{9.3}
\]
G170 identifies the `d>1` aggregate Poisson zero mode in (9.1) with exactly the same ordinary major:
\[
\sum_{d>1\ \mathrm{zero\ modes}}
M_0
=
\mathfrak S(N)N+O_A(NL^{-A}).
\tag{9.4}
\]
The `d=1` centered atom contributes no new major at this precision.  Thus there is neither a missing main nor a doubled main.

This also explains the apparent tension with Route085's statement that the complete physical high packet has no independent major.  Route088/091 is a different, fully Möbius-inverted localization of the **whole** `r_Lambda`/centered convolution.  Its many local Poisson zero modes collectively reconstruct the ordinary major which Route085 has already assigned to the low/major side.  They must therefore be globally subtracted/recombined before one identifies the residual with the minor-only object.

---

## 10. Can the certified Route088 root boxes now be removed?

Yes, but only in the following precise sense.

For every Route088 box `Q` lying in a G165/G166-certified fixed compact subregion (so a fixed exponent margin survives polylogarithmic box aggregation), write its exact Poisson decomposition as
\[
\mathcal B_Q=M_{0,Q}+E_Q,
\tag{10.1}
\]
where G165/G166 certify `E_Q` in their covered root/interior range (with the G165 short-`H` repair where required).  Summing over a set `R` of certified boxes gives
\[
\sum_{Q\in R}\mathcal B_Q
=
\sum_{Q\in R}M_{0,Q}
+
\sum_{Q\in R}E_Q.
\tag{10.2}
\]
The second sum is the part that may now be discarded at the certified error scale.  The first sum **must remain in the global main ledger**.  After adding the zero modes of *all* boxes, certified and uncertified,
\[
\sum_QM_{0,Q}
=
\mathfrak S(N)N+O_A(NL^{-A}),
\tag{10.3}
\]
and that unique main is then recombined with Route085/G151.

Therefore the certified root off-zero boxes are legally removable from the **residual coupled minor**, not because their entire localized contribution is small, but because their nonzero-frequency discrepancy is small and their retained zero-frequency mains have now been globally identified.

What remains unresolved is still substantial:

- off-zero transition collars outside the certified Route088 range;
- additive endpoint/high-high regions not covered by the BC theorem normalization;
- any other uncovered factor boxes;
- the centered discrete `d=1` minor atom `mathfrak S(N)C_{mu,mathfrak m}(N)`;
- aggregation of all remaining errors at the pointwise fixed target.

No Goldbach closure follows.

---

## 11. Hostile checks and failure modes ruled out

1. **Wrong Poisson density:** refuted.  The zero mode is `1/a_0=g/a`, equivalently `g/(ac)=1/[a,c]` after `y=cd`; no `phi` factor occurs.
2. **Dropping nonprimitive pairs:** refuted.  They create the `p|N` local factor and are essential.
3. **Prime-power dependence in `N`:** absent for the right reason.  Möbius support only sees whether `p|N`.
4. **Bad `p=2` normalization:** refuted.  For even `N`, the factor is exactly `2`; for odd `N` it would vanish.
5. **Hidden squarefull states:** absent.  `mu(a)mu(c)` restricts local exponents to `0,1`.
6. **Treating G106 as literally the theorem needed:** refuted.  A new two-dimensional coefficient lemma is required and proved above.
7. **Mixed Perron pole:** absent.  Sequential contour shifting crosses only the simple `s=0` then `t=0` residues supplied by the two reciprocal-zeta zeros against the two logarithmic `1/s^2,1/t^2` kernels.
8. **Endpoint half-weight:** absent for logarithmic Perron because `log_+(1)=0`.
9. **Additive endpoint main:** absent.  The collars are `O(alpha_0 L^5)` by an absolute lcm-kernel bound.
10. **Smearing `d=1` into the ordinary zero mode:** forbidden.  In the ordinary identity it is zero; in Route086 it is the separate centered atom `S C_mu`.
11. **Arbitrary smooth-extension invariance:** false if interpreted literally at the level of `h=0`.  The correct statement is invariance modulo explicit boundary correctors, and those correctors are arbitrary-log small because they have no residue.
12. **Sectorwise main deletion:** still forbidden.  Only the complete zero-mode ledger equals `S(N)N`.
13. **Double counting Route085's major:** avoided.  The reconstructed zero-mode main is the same ordinary major already present in Route085/G151, not an additional one.
14. **Prime-prime conclusion from von Mangoldt main:** not made.  Proper prime powers remain separately negligible only after the usual subtraction.

---

## 12. Primary and project sources checked

Project protocol/task/routes/audits read directly:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G170.md`
- Routes 006, 064, 080, 083, 085, 086, 088, 091
- G106, G116, G150, G151, G165, G166
- Route091-linked G07, G21, G28

Primary sources checked directly from the project cache:

- **Bettin--Chandee**, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769 source; Corollary c1 was checked for the determinant main `((n1,n2)/(n1 n2))` and solvability `(n1,n2)|Delta`.
- **Huang--Li**, `Huang-Li_CANT_2019_updated.tex` from the G35 source cache; the standard binary Goldbach singular series and their Goldston--Yildirim/Perron coefficient lemma were checked as independent normalization/contour models.
- The standard full major-arc normalization used in G07/G151 is consistent with the same `mathfrak S(N)N` factor.

---

## Final assessment

**[proved_lemma]** Route091's exact Euler factors and singular-series residue are correct.

**[proved_lemma]** A uniform two-variable coefficient theorem holds down to the promoted subpower cutoff `alpha_0`, by sequential zero-free-region Perron shifts; this is a new two-dimensional lemma, though it uses no new deep input beyond G106's contour technology.

**[proved_lemma]** The sharp aggregate zero mode is `mathfrak S(N)N+O_A(N/log^A N)`, with additive endpoint collars arbitrary-log negligible.

**[proved_lemma with explicit normalization condition]** A complete legal smooth partition has the same aggregate main.  First-chart off-lattice smoothing is not exactly canonical at the `h=0` level, but its explicitly retained boundary corrector has no residue and is arbitrary-log negligible.

**[proved structural consequence]** Route088's G165/G166-certified fixed-compact off-zero root/interior boxes can now be removed from the residual coupled minor after retaining their zero modes in the global ledger and performing the complete recombination.  Their zero modes themselves cannot be deleted sectorwise.

**[open]** The remaining uncovered off-zero boxes and the centered `d=1` minor atom are still unresolved.  Goldbach remains open.
