# G828 RESULT — exact level-d Kuznetsov spectralization of the joint M2 packet

Date: 2026-09-01
Logical session: `s_9841c60c8cdee71e959cb160`

## Verdict

\[
\boxed{\textbf{EXACT SPECTRALIZATION ACHIEVED; THE SHORT }h\textbf{-FAMILY BECOMES A GENUINE LEVEL-}d\textbf{ SPECTRAL COEFFICIENT.}}
\]

After an exact Ramanujan baseline subtraction, the hard joint reciprocal cell

\[
\mathcal T_d(C)
 =\sum_{h\asymp H\atop (h,s)=1} a_h
   \sum_{p_1,p_2\asymp P} b_1(p_1)b_2(p_2)
   e_d\!\left(C h\overline{p_1p_2}\right),
\qquad P^2=dH,
\tag{0.1}
\]

with fixed adversarial target `N` hidden only in the unit `C`, admits a source-legal two-stage transform:

1. **finite Kloosterman completion**, preserving `h,p1,p2` linearly;
2. **level-`d` Kuznetsov at the infinity cusp**, which isolates the physical geometric orbit `c=d` and turns the material `h`-packet into automorphic Fourier coefficients.

No positive `|H|` restoration occurs in this transform. The exact centered output satisfies

\[
\boxed{
 |\mathcal T_d^{\circ}(C)|
 \ll (\log N)^{O(1)}\,
       \sqrt{dH\,V_d},
}
\tag{0.2}
\]

where

\[
V_d
 :=\sum_{r\in(\mathbb Z/d\mathbb Z)^\times}
 \left|F_d(r)-\frac{T_d}{\phi(d)}\right|^2,
\tag{0.3}
\]

\[
F_d(r)=\sum_{p_1p_2\equiv r\ (d)} b_1(p_1)b_2(p_2),
\qquad
T_d=\sum_{p_1,p_2}b_1(p_1)b_2(p_2).
\tag{0.4}
\]

Thus the original missing material factor `H` is reduced to the very concrete fixed-modulus requirement

\[
\boxed{V_d\ll P^2(\log N)^{O(1)}}
\tag{0.5}
\]

for the hard large-`d` shells. Since `P^2=dH`, (0.5) gives `|T_d^circ| \ll dH (log N)^{O(1)}`, exactly paying the full material scale. With prime-indicator normalization, the natural diagonal size is actually `P^2/(log P)^2`, which would additionally supply a logarithm at the spectral output.

The large unit-support mean that would otherwise saturate the spectral norm is not an obstruction: it is an **exact Ramanujan baseline** and contributes only `H^2 N^{o(1)}` per hard `d` cell, hence `QH N^{o(1)}` after the inherited `H^{-1}` normalization and level restoration, power-small compared with the critical `Q^2` because `H\le Q^{1/6+o(1)}`.

What remains open is (0.5), or an equally strong **signed cross-level relative-trace substitute**. For factorable two-prime coefficients, (0.5) is exactly a nonprincipal fixed-modulus fourth/cross-fourth moment of prime character sums:

\[
\boxed{
V_d=\frac1{\phi(d)}
\sum_{\chi\bmod d\atop \chi\ne\chi_0}
|P_1(\chi)P_2(\chi)|^2,
\qquad
P_i(\chi)=\sum_{p\asymp P}b_i(p)\chi(p).
}
\tag{0.6}
\]

No source-legal theorem establishing the required diagonal-scale bound (0.5) uniformly for the fixed adversarial squarefree hard moduli was found or proved here. Ordinary second-stage Cauchy/large-sieve estimates do not create it; they replace the needed centered arithmetic variance by a positive ambient norm and lose the remaining gain.

So G828 gives a genuine new spectral coordinate/reduction, but **does not close M2**. Binary Goldbach remains **OPEN**.

---

## 1. Frozen corrected starting point

The controlling frozen inputs are G718, G742, G789, G790, G794 and G795.

G790 gives, for odd squarefree primitive conductor `r`,

\[
\mathcal K_r(u)
=\mu(r)\sum_{d\mid r}\frac1{\phi(r/d)}
 e_d\!\left(\overline{r/d}\,\bar u\right).
\tag{1.1}
\]

Writing `v=r/d`, G795 proves on the inherited unit support

\[
 e_d\!\left(\bar v\,\bar u\right)
 =e_d\!\left(Nh\,\overline{s p_1p_2v}\right).
\tag{1.2}
\]

Hence on each descended hard cell we may write

\[
C\equiv N\overline{s v}\pmod d,
\qquad (C,d)=1,
\tag{1.3}
\]

and the live reciprocal phase is precisely

\[
e_d(C h\overline{p_1p_2}).
\tag{1.4}
\]

The mask

\[
(h,s)=1
\tag{1.5}
\]

is retained in `a_h`; no replacement by an unmasked interval is made. The physical divisor coefficient `mu(r)/phi(v)`, lift coefficient, Möbius/kappa/root-number signs, and one-count state weights remain outside the linear transform and are not reused after positivity.

G794 proves that freezing `h` and estimating the prime reciprocal sum pointwise is insufficient: restoring the material family costs

\[
H=Q^{2\beta-1},\qquad 4/7<\beta<7/12,
\tag{1.6}
\]

which dwarfs the tiny pointwise power from the current prime reciprocal theorem. G828 therefore never freezes `h`.

Small divisor shells already have the inherited G790 coefficient-mass deletion. The spectral issue below is aimed at the hard large-`d` shells, especially `d=Q^{1-o(1)}`.

---

## 2. Exact finite Kloosterman completion with `h` retained

Use the classical convention

\[
S(m,n;d)=\sum_{x\bmod d}^{*}
 e_d(m\bar x+n x).
\tag{2.1}
\]

For every unit `u mod d`, finite additive orthogonality gives

\[
\boxed{
 e_d(m\bar u)
 =\frac1d\sum_{a\bmod d}S(m,a;d)e_d(-au).
}
\tag{2.2}
\]

Indeed, after expanding `S(m,a;d)`, the complete `a`-sum forces `x=u`.

Apply (2.2) with `m=Ch` and `u=p_1p_2`. Put

\[
B_d(a)=\sum_{p_1,p_2}b_1(p_1)b_2(p_2)e_d(-a p_1p_2).
\tag{2.3}
\]

Then exactly

\[
\mathcal T_d(C)
=\frac1d\sum_{a\bmod d}B_d(a)
 \sum_{h\asymp H\atop(h,s)=1}a_h S(Ch,a;d).
\tag{2.4}
\]

Because `C` is a unit, changing the Kloosterman summation variable `x=Cy` gives

\[
\boxed{S(Ch,a;d)=S(h,Ca;d).}
\tag{2.5}
\]

After the permutation `b=Ca mod d`,

\[
\boxed{
\mathcal T_d(C)
=\frac1d\sum_{b\bmod d}B_d(C^{-1}b)
 \sum_{h\asymp H\atop(h,s)=1}a_h S(h,b;d).
}
\tag{2.6}
\]

This is the exact interface needed for Kuznetsov: the **physical short variable `h` is now literally one Kloosterman Fourier index**. The fixed target `N`, lift state and descendant data are confined to the permutation `b -> C^{-1}b`; they have not been averaged.

**Status:** proved exact lemma; no external theorem.

---

## 3. The necessary Ramanujan baseline subtraction

A direct spectral norm of `B_d` is misleading because all products `p_1p_2` lie in the unit group modulo `d`. Uniform mass on the unit group already has many nonzero additive Fourier modes.

Group the physical two-prime coefficient by reduced residues:

\[
F_d(r)=\sum_{p_1p_2\equiv r\ (d)}b_1(p_1)b_2(p_2),
\qquad r\in(\mathbb Z/d\mathbb Z)^\times,
\tag{3.1}
\]

and let

\[
T_d=\sum_{r}^{*}F_d(r).
\tag{3.2}
\]

Define the centered reduced-residue coefficient

\[
F_d^\circ(r)=F_d(r)-\frac{T_d}{\phi(d)}.
\tag{3.3}
\]

Its additive transform is

\[
B_d^\circ(a)=\sum_{r}^{*}F_d^\circ(r)e_d(-ar).
\tag{3.4}
\]

Since

\[
c_d(a)=\sum_{r\bmod d}^{*}e_d(ar),
\tag{3.5}
\]

we have the exact decomposition

\[
\boxed{
B_d(a)=\frac{T_d}{\phi(d)}c_d(-a)+B_d^\circ(a),
\qquad B_d^\circ(0)=0.
}
\tag{3.6}
\]

The corresponding baseline in the original reciprocal sum is even simpler. Inversion permutes the unit group, so for every unit `Ch`,

\[
\frac{T_d}{\phi(d)}\sum_{r}^{*}e_d(Ch\bar r)
=\frac{T_d}{\phi(d)}c_d(Ch).
\tag{3.7}
\]

For the squarefree hard shells and `(Ch,d)=1`,

\[
\boxed{c_d(Ch)=\mu(d).}
\tag{3.8}
\]

Thus

\[
\boxed{
\mathcal T_d^{\rm base}(C)
=\frac{\mu(d)T_d}{\phi(d)}
 \sum_{h\asymp H\atop(h,s)=1}a_h.
}
\tag{3.9}
\]

This is not claimed to cancel by sign. It is bounded directly. With `|T_d|\ll P^2(\log N)^{O(1)}` and the physical `h` envelope,

\[
|\mathcal T_d^{\rm base}|
\ll \frac{P^2H}{d}(\log N)^{O(1)}
=H^2(\log N)^{O(1)},
\tag{3.10}
\]

because `P^2=dH`. Restoring the inherited shell/lift `l^1` budgets and the `H^{-1}` normalization gives at most

\[
QH N^{o(1)}=Q^2\,Q^{2\beta-2+o(1)},
\tag{3.11}
\]

which is power-small on `beta<7/12` (at the upper endpoint, `H/Q<=Q^{-5/6+o(1)}`).

So the unit-support mean should be removed **before** the positive spectral norm. If it is left inside `B_d`, Parseval records its large Ramanujan vector and obscures the actual arithmetic fluctuation.

**Status:** proved exact decomposition and scale reduction using inherited shell-count budgets.

---

## 4. Centered Parseval identity and the exact variance target

Extend `F_d^circ` by zero off the unit group. Ordinary additive Parseval gives

\[
\boxed{
\sum_{a\bmod d}|B_d^\circ(a)|^2
=d\sum_{r\bmod d}^{*}
 \left|F_d(r)-\frac{T_d}{\phi(d)}\right|^2
=dV_d.
}
\tag{4.1}
\]

There is no `a=0` term because `B_d^circ(0)=0`.

This identity is the arithmetic content that survives the exact Kloosterman lift. It also identifies why a purely formal Kloosterman/Fourier recoding cannot itself create a gain: the transform is norm-preserving; the only possible gain comes from the fact that the physical two-prime convolution may have small **centered** reduced-residue variance.

For factorable coefficients define

\[
P_i(\chi)=\sum_{p\asymp P}b_i(p)\chi(p).
\tag{4.2}
\]

Multiplicative Plancherel on `(Z/dZ)^x` then gives exactly

\[
\boxed{
V_d
=\frac1{\phi(d)}
\sum_{\chi\bmod d\atop\chi\ne\chi_0}
|P_1(\chi)P_2(\chi)|^2.
}
\tag{4.3}
\]

Thus the post-spectral bottleneck is not vague. It is a fixed-modulus nonprincipal cross-fourth moment of the two physical prime sums.

**Status:** proved exact identities.

---

## 5. Isolating the physical modulus `c=d` inside level-`d` Kuznetsov

Take the trivial multiplier on `Gamma_0(d)` and the cusp pair `(infinity,infinity)`. Drappeau's primary source records

\[
\mathcal C(\infty,\infty)=d\mathbb N
\tag{5.1}
\]

and the corresponding Kloosterman sum is the classical `S(m,n;c)`.

Split the nonzero additive index `b` into multiplicative cells `b\asymp A` of fixed ratio strictly less than `2`; if necessary split the `h` localizer into a bounded number of similarly narrow cells. On one such cell

\[
x_d(b,h)=\frac{4\pi\sqrt{bh}}d
\asymp X_A:=\frac{\sqrt{AH}}d.
\tag{5.2}
\]

Because the cell ratio is `<2`, one can choose a smooth test `phi_A` satisfying

- `phi_A(x)=1` throughout the `c=d` physical `x_d(b,h)` range;
- its support is disjoint from every `x_d(b,h)/k`, `k>=2`;
- `||phi_A^(j)||_infty << X_A^{-j}` for the derivative orders required by Kuznetsov.

Since the geometric moduli are exactly `d,2d,3d,...`, the Kuznetsov geometric side then contains **only `c=d`** on that cell. Consequently

\[
\frac1d\sum_{b\asymp A}B_d^\circ(C^{-1}b)
\sum_{h\asymp H}a_h S(h,b;d)
\tag{5.3}
\]

is represented exactly by the holomorphic + Eisenstein + Maaß spectral sides at level `d`. If the physical `h` packet has both signs, split signs and use the same-sign/opposite-sign Kuznetsov formulas separately.

This is a genuine spectralization, not a metaphorical relabeling of `h`: on the spectral side the two coefficient packets are

\[
\sum_{b\asymp A}B_d^\circ(C^{-1}b)\sqrt b\,\overline{\rho_f(b)},
\qquad
\sum_{h\asymp H\atop(h,s)=1}a_h\sqrt h\,\rho_f(h),
\tag{5.4}
\]

with the mask carried exactly in the second packet.

**Status:** rigorous application of the primary Kuznetsov formula after an explicit cell partition.

---

## 6. Regular spectrum: no positive `H` cardinality

Drappeau's regular spectral large sieve states, in his normalization, that for a sequence supported on `M<n<=2M`, the holomorphic, Maaß and Eisenstein quadratic forms up to spectral height `T` are bounded by

\[
\ll_\varepsilon
\left(T^2+q_0^{1/2}\mu(\mathfrak a)M^{1+\varepsilon}\right)
\|a_M\|_2^2.
\tag{6.1}
\]

Here the multiplier is trivial (`q_0=1`) and the infinity cusp is equivalent to the representative `1/d`, so

\[
\mu(\infty)=1/d.
\tag{6.2}
\]

Both coefficient lengths satisfy `A<=d` and `H<d`. The Hankel transforms of `phi_A` have rapidly decaying regular spectral tails; dyadic summation in `T` therefore gives, up to fixed logarithmic/seminorm losses,

\[
\sum_{\rm regular\ spec}
\left|\sum_{b\asymp A}B_d^\circ(C^{-1}b)\sqrt b\rho_f(b)\right|^2
\ll (\log N)^{O(1)}\|B_{d,A}^\circ\|_2^2,
\tag{6.3}
\]

and

\[
\sum_{\rm regular\ spec}
\left|\sum_{h\asymp H\atop(h,s)=1}a_h\sqrt h\rho_f(h)\right|^2
\ll (\log N)^{O(1)}\|a_H\|_2^2.
\tag{6.4}
\]

Cauchy on the spectral side therefore costs `||a_H||_2`, not the cardinality `H`. For bounded/smooth physical weights,

\[
\|a_H\|_2\ll H^{1/2}(\log N)^{O(1)}.
\tag{6.5}
\]

This is precisely the gain G794 could not obtain by freezing `h`.

---

## 7. Exceptional spectrum is compatible with the same scale

The small Bessel argument is potentially dangerous because

\[
X_A=\frac{\sqrt{AH}}d\ll1.
\tag{7.1}
\]

Drappeau's Hankel bound allows exceptional parameters `t_f in iR` to grow like

\[
X_A^{-2|t_f|}
=\left(\frac{d^2}{AH}\right)^{|t_f|}
=\left(\frac dA\right)^{|t_f|}
 \left(\frac dH\right)^{|t_f|}.
\tag{7.2}
\]

This factor splits exactly between the two spectral coefficient packets.

Drappeau's individual-level exceptional large sieve controls

\[
E_{d,\infty}(Y,(c_n))
=\sum_{t_f\in i\mathbb R}
Y^{2|t_f|}
\left|\sum c_n\sqrt n\rho_f(n)\right|^2
\tag{7.3}
\]

with regular-spectrum quality whenever the coefficient length `M<d` and

\[
Y\le d/M.
\tag{7.4}
\]

Apply this to the `b` packet with `Y_b=d/A` and to the `h` packet with `Y_h=d/H`. The product of the two Cauchy weights is exactly (7.2). Hence the exceptional spectrum obeys the same logarithmic-scale bound as (6.3)--(6.4); no unaccounted Selberg-eigenvalue power is lost.

This matching of the two exceptional weights is an important positive feature of the present two-stage transform.

**Status:** source-legal positive use of Drappeau's individual-level exceptional large sieve.

---

## 8. The resulting spectral bound

Apply Cauchy on the complete spectral side of each `A` cell and then Cauchy over the `O(log d)` multiplicative cells. The permutation `b -> C^{-1}b` preserves the full `l^2` norm. Sections 6--7 give

\[
|\mathcal T_d^\circ(C)|
\ll (\log N)^{O(1)}
\left(\sum_{a\bmod d}|B_d^\circ(a)|^2\right)^{1/2}
\|a_H\|_2.
\tag{8.1}
\]

Using (4.1) and `||a_H||_2<<H^{1/2}(log N)^{O(1)}`,

\[
\boxed{
|\mathcal T_d^\circ(C)|
\ll (\log N)^{O(1)}\sqrt{dH\,V_d}.
}
\tag{8.2}
\]

At the balanced M2 scale

\[
P^2=dH,
\tag{8.3}
\]

so the required per-hard-level critical bound

\[
|\mathcal T_d^\circ(C)|\ll dH(\log N)^{O(1)}=P^2(\log N)^{O(1)}
\tag{8.4}
\]

follows from exactly

\[
\boxed{V_d\ll P^2(\log N)^{O(1)}.}
\tag{8.5}
\]

The important point is that **the full material factor is paid if the two-prime residue convolution has only diagonal-scale variance**. No `H`-cardinality restoration remains in (8.2).

For unweighted prime indicators, the literal collision diagonal is of order `P^2/(log P)^2`; therefore a diagonal-strength version of (8.5) would also naturally return a logarithmic gain. The exact logarithmic bookkeeping depends on the physical prime normalization and localizer seminorms and is not promoted here to a completed M2 estimate.

---

## 9. What the second stage must prove

Equation (4.3) rewrites the sufficient variance theorem as

\[
\boxed{
\sum_{\chi\ne\chi_0\ (d)}
|P_1(\chi)P_2(\chi)|^2
\ll \phi(d)P^2(\log N)^{O(1)}.
}
\tag{9.1}
\]

This is the exact fixed-modulus second-stage target after spectralizing `h`.

A generic multiplicative large sieve applied to the product sequence of length `P^2=dH` does not prove (9.1): its ambient length already exceeds the modulus by the same factor `H` that the original problem is trying to pay. Likewise, applying an ordinary positive spectral/character norm after expanding the physical divisor/level family loses the Möbius/root-number covariance and is not a valid substitute for a signed theorem.

There are therefore two viable successor formulations.

### A. Per-level centered semiprime variance theorem

Prove (8.5)/(9.1) uniformly for every squarefree hard `d` and the actual smooth prime weights. This would combine directly with the exact level-`d` spectralization.

### B. Signed cross-level relative trace

Retain the physical G790/G795 coefficient

\[
\mu(r)\,\phi(v)^{-1}\times(\text{lift / mask / one-count weights}),
\qquad r=vd,
\tag{9.2}
\]

outside the level-`d` spectral transform and prove the needed aggregate estimate **before** Cauchy in `d`. Such a theorem may be weaker than (9.1) on individual levels because the genuine physical Möbius signs can then participate across levels.

Hu--Petrow--Young's 2026 generalized PGL(2) PBK formula demonstrates that nonarchimedean projectors and unipotent relative-trace constructions can be built in a flexible adelic framework, but its published theorem is not a black-box estimate for the varying squarefree levels and modulus-dependent semiprime Fourier vectors in (9.2). G828 therefore uses it only as architecture evidence, not as a positive bound.

A formal second Kuznetsov or Hilbert-space vectorization is insufficient: as in the exact Fourier/Parseval identities above, a unitary basis change preserves ambient norm. The missing gain must be a theorem about the **restricted physical semiprime subspace** or the **signed cross-level family**.

---

## 10. Why the large Ramanujan vector must not be confused with the hard variance

If one applies Cauchy to the uncentered `B_d`, the uniform unit component alone has

\[
B_d^{\rm base}(a)=\frac{T_d}{\phi(d)}c_d(-a).
\tag{10.1}
\]

Parseval for the unit indicator gives

\[
\sum_{a\bmod d}|c_d(a)|^2=d\phi(d),
\tag{10.2}
\]

hence

\[
\|B_d^{\rm base}\|_2^2
=|T_d|^2\frac d{\phi(d)}.
\tag{10.3}
\]

That norm is of the same order as the total two-prime mass and would appear to leave an `H^{1/2}` deficit after spectral Cauchy. But (3.7)--(3.10) show that this component is explicitly evaluable and power-small in the physical packet. It should therefore be removed linearly, not paid for by a positive spectral norm.

This distinction is the main repair to the naive spectral architecture.

---

## 11. Primary-source audit

### Sary Drappeau

Primary source read directly from the cached TeX:

Sary Drappeau, *Sums of Kloosterman sums in arithmetic progressions, and the error term in the dispersion method*, Proc. London Math. Soc. 114 (2017), 684--732, DOI `10.1112/plms.12022`; arXiv `1504.05549`.

The cached source hash is

`871f1f293d2a72d940e8660804ff000b2a64de87d0098ba2aafcb5eccf69b763`.

Directly checked:

- lines 358--391: `Gamma_0(q)`, infinity cusp, `C(infinity,infinity)=q N`, and the ordinary/twisted Kloosterman normalization;
- lines 470--473: regular and exceptional Hankel-transform bounds;
- lines 479--493: same-sign and opposite-sign Kuznetsov formulas;
- lines 539--549: regular spectral large sieve;
- lines 603--615: individual-level weighted exceptional spectral large sieve and its `Y<=q/N` good range.

Current-status check on 2026-09-01 found the 2017 PLMS published article and the arXiv record; no correction/withdrawal affecting these statements was found.

### Hu--Petrow--Young

Yueke Hu, Ian Petrow, Matthew P. Young, *A generalized PGL(2) Petersson/Bruggeman-Kuznetsov formula for analytic applications*, Forum of Mathematics, Sigma 14 (2026), e27, DOI `10.1017/fms.2026.10176`.

Current publisher record checked on 2026-09-01: published online 24 February 2026. The paper develops generalized PBK formulas through an adelic relative-trace construction with local nonarchimedean test operators and proves an optimal large-sieve application for its own automorphic families. No theorem from it is imported positively into (8.2); it is only evidence that the proposed cross-level relative-trace architecture is mathematically natural.

No target average is used as a positive substitute anywhere in G828.

---

## 12. Diagnostics

`CHECKER.py` verifies finite instances of:

1. the inverse-Fourier Kloosterman identity (2.2);
2. the scaling identity (2.5);
3. the exact Ramanujan baseline split (3.6);
4. centered additive Parseval (4.1);
5. the uniform-unit reciprocal baseline (3.7).

Recorded result:

```text
ALL G828 FINITE IDENTITIES PASSED
checks 1784
```

These computations are diagnostic only.

---

## 13. Claim classification

| Claim | G828 status |
|---|---|
| corrected M2 phase `e_d(C h overline(p1p2))`, fixed `N`, mask `(h,s)=1` | frozen inherited input |
| exact finite Kloosterman lift (2.2)--(2.6) | **proved lemma** |
| exact unit Ramanujan baseline split (3.6)--(3.9) | **proved lemma** |
| baseline is power-small after inherited physical restoration | **proved scale consequence** |
| centered Parseval / character moment identities (4.1), (4.3) | **proved lemma** |
| level-`d` infinity-cusp Kuznetsov isolates `c=d` after narrow cell partition | **proved/source-legal transform** |
| regular spectral norm has no positive `H` cardinality | **proved from primary spectral large sieve** |
| exceptional spectrum can be split with `Y_b=d/A`, `Y_h=d/H` at regular quality | **proved from primary exceptional large sieve** |
| bound `|T_d^circ| << log^O sqrt(d H V_d)` | **proved theorem in G828** |
| diagonal-scale fixed-modulus variance `V_d << P^2 log^O` for actual prime weights | **OPEN input** |
| signed cross-level relative-trace replacement for that variance | **OPEN theorem target** |
| whole M2 closed | **NO** |
| binary Goldbach proved | **NO — remains OPEN** |

---

## 14. Strongest successor packet

The next task should not ask merely for “spectral reciprocity” in the abstract. G828 has already produced the exact spectral coordinate. The sharp successor is one of:

\[
\boxed{
\textbf{M2 fixed-modulus centered semiprime variance:}
\quad
V_d\ll P^2(\log N)^{-B}
\text{ at }P^2=dH,
}
\tag{14.1}
\]

with the actual smooth prime weights and every fixed adversarial hard squarefree `d`, or

\[
\boxed{
\textbf{M2 signed cross-level PBK theorem: preserve }\mu(r),v,s,h,p_1,p_2
\textbf{ through the level sum and save the missing variance factor before positivity.}
}
\tag{14.2}
\]

The first target is equivalent to a nonprincipal fourth/cross-fourth moment of the two prime character sums. The second is potentially more flexible because it can exploit the physical cross-level signs that a per-level variance theorem discards.

**M2 remains OPEN. Binary Goldbach remains OPEN.**
