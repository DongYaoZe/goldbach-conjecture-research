# Parent Route 021 — Uniform Titchmarsh large-shift match, Möbius-modulus mismatch, and DFI/BC exponent barrier

Date: 2026-08-29

Status: **[proved theorem-interface mismatch + exact exponent audit]**. This route starts from the exact Route018/019 reflected-prime geometry and asks whether the large-shift Uniform Titchmarsh machinery of Assing–Blomer–Li (ABL) can absorb the remaining Möbius sign on the divisor/modulus variable. The large-shift geometry matches extremely well, but the arithmetic weight lands on the wrong variables in the published Type-II theorem. Freezing the remaining variables and replacing the ABL quintilinear estimate by the classical arbitrary-coefficient Duke–Friedlander–Iwaniec (DFI) bilinear theorem, or by Bettin–Chandee (BC) trilinear Kloosterman-fraction bounds, is quantitatively far too weak at the critical convolution length `nu=1/5`.

No new Goldbach estimate is proved here.

## 1. Why Uniform Titchmarsh is the right geometry

ABL, *Uniform Titchmarsh divisor problems* (arXiv:2005.13915; Adv. Math. 393 (2021), 108076), prove a prime-in-AP theorem with

\[
Q\le x^{1/2+\delta},\qquad |a_1|\le x^{1+\delta},
\]

and use it to obtain Titchmarsh-type formulae uniformly for shifts comparable with the main variable. Thus the reflected Goldbach geometry with a fixed target/shift of size `x` is not excluded merely because the residue/shift is large.

Their Type-II proposition allows arbitrary divisor-bounded coefficients on the two prime-decomposition variables `m,n`. However, the large AP modulus `q` itself is only summed with a smooth cutoff `gamma(q)` (and congruence restrictions modulo small auxiliary moduli). There is no stated arithmetic coefficient `lambda_q` on the modulus.

This matters for Route018/019 because the parity weight is precisely a Möbius-type arithmetic weight on the divisor/modulus variable.

## 2. Exact location of the missing weight in the ABL proof

In ABL Section 4, after Cauchy–Schwarz, Möbius inversion for coprimality, and Poisson summation, the critical nonzero-frequency expression contains

\[
\sum_{q_1,q_2}\gamma(q_0\delta_1q_1)\gamma(q_0\delta_2q_2)
\sum_{n_1,n_2}\beta_{n_0n_1}\overline{\beta_{n_0n_2}}
\sum_{0<|h|<H'} \cdots
\]

with phase

\[
e\!\left(
 a_1h\frac{n_1-n_2}{q_0}
 \frac{\overline{q_1a_2n_0n_2\delta_1}}{n_1\delta_2q_2}
\right).
\tag{1}
\]

ABL then apply their general Kloosterman theorem `thm-dr` with

\[
\mathbf c=q_2,\qquad \mathbf d=q_1,
\]

while the theorem's general coefficient sequence is `b_{n,r,s}` on *different* variables. Thus an inserted factor such as

\[
\mu(q_1)\mu(q_2)
\]

would sit directly on the two Kloosterman modulus variables `c,d`; it cannot simply be absorbed into the published arbitrary `b_{n,r,s}` slot.

The character-convolution extension in ABL does not fix this. Fixed/small-conductor Dirichlet-character weights are periodic and can be handled by splitting into finitely many residue classes. Möbius is not such a fixed-period weight.

## 3. Exact DFI rewrite for fixed `n1,n2,h`

Fix all small auxiliary variables and a nonzero-frequency triple `(n1,n2,h)`. Put

\[
C=a_2n_0n_2\delta_1,\qquad B=n_1\delta_2,
\]

and define

\[
m'=Cq_1,\qquad n'=Bq_2.
\tag{2}
\]

On the ABL support the relevant coprimalities ensure `(m',n')=1`. Then (1) is exactly

\[
\boxed{
 e\!\left(
 A_{\rm eff}\frac{\overline{m'}}{n'}
 \right),
\qquad
A_{\rm eff}=a_1h\frac{n_1-n_2}{q_0}.
}
\tag{3}
\]

So for fixed `(n1,n2,h)`, the oscillatory part really is a classical DFI bilinear Kloosterman-fraction sum, and arbitrary Möbius coefficients on `q1,q2` can be placed into sparse coefficient sequences supported at the multiples (2).

Importantly, the *large numerator is not the fatal problem*. In the exponent model used by ABL, write

\[
Q=x^{1/2+o(1)},\qquad N_0=x^{\nu+o(1)},\qquad M_0=x/N_0,
\]

where `N0` denotes the short Type-II convolution length. Their Poisson frequency satisfies

\[
H'\ll x^{o(1)}\frac{Q^2}{M_0}
=x^{\nu+o(1)}.
\]

Since `|n1-n2|\ll N0/n0`, while `a1\le x^{1+o(1)}`, one gets

\[
A_{\rm eff}\ll x^{1+2\nu+o(1)}.
\tag{4}
\]

The DFI geometric lengths in (2) are, up to `x^{o(1)}` factors,

\[
M_{\rm DFI}\asymp N_{\rm DFI}\asymp QN_0
=x^{1/2+\nu+o(1)},
\tag{5}
\]

and hence

\[
M_{\rm DFI}N_{\rm DFI}=x^{1+2\nu+o(1)}.
\tag{6}
\]

Therefore

\[
\boxed{
A_{\rm eff}/(M_{\rm DFI}N_{\rm DFI})\le x^{o(1)}.
}
\tag{7}
\]

This is a useful correction to the naive fear that the reflected large shift automatically makes DFI trivial.

## 4. Why DFI Theorem 2 still fails quantitatively

The sparse sequences in (2) contain only about `Q` nonzero values each. For unit-size Möbius/smooth coefficients,

\[
\|\alpha\|_2\|\beta\|_2=x^{1/2+o(1)}.
\tag{8}
\]

DFI Theorem 2 gives

\[
\mathcal B_A(M,N)
\ll
\|\alpha\|_2\|\beta\|_2
(A+MN)^{3/8}(M+N)^{11/48}(MN)^\varepsilon.
\tag{9}
\]

Using (4)--(8), its `x`-exponent is

\[
\frac12+\frac38(1+2\nu)+\frac{11}{48}\left(\frac12+\nu\right)
=
\frac{95}{96}+\frac{47}{48}\nu.
\tag{10}
\]

The direct `q1,q2` counting bound has exponent `1+o(1)`. Thus the DFI replacement gains a power only if

\[
-\frac1{96}+\frac{47}{48}\nu<0,
\]

i.e.

\[
\boxed{\nu<\frac1{94}.}
\tag{11}
\]

At the critical Lichtman/ABL convolution scale

\[
\nu=\frac15,
\]

DFI (9) is worse than direct counting by

\[
\boxed{x^{89/480+o(1)}}.
\tag{12}
\]

DFI Theorem 1 is also unusable in this near-balanced inflated-length configuration: its second term contains `min(M,N)` and is already at least a factor `x^{\nu+o(1)}` worse than direct `q1q2` counting after the sparse coefficient norms are inserted.

Hence "DFI allows arbitrary coefficients" is not enough. The ABL proof crucially gains from simultaneously retaining additional `n1,n2,h` averaging.

## 5. Averaging `h` with Bettin--Chandee is still not enough

One can improve the frozen-variable experiment slightly by keeping the Poisson frequency `h` as the third variable in the Bettin--Chandee trilinear Kloosterman-fraction theorem, while still fixing `n1,n2`.

Here the third length is

\[
A=H'=x^{\nu+o(1)},
\]

and the three coefficient `L^2` norms together contribute

\[
x^{1/2+\nu/2+o(1)}.
\]

The two BC terms, divided by the trivial `q1 q2 h` count `x^{1+\nu+o(1)}`, have exponent gaps

\[
\boxed{-\frac1{40}+\frac45\nu}
\tag{13}
\]

and

\[
\boxed{-\frac1{16}+\frac78\nu}.
\tag{14}
\]

Thus they save a power only for, respectively,

\[
\boxed{\nu<\frac1{32}}
\qquad\text{or}\qquad
\boxed{\nu<\frac1{14}}.
\tag{15}
\]

At `nu=1/5` the two terms exceed trivial counting by

\[
\boxed{x^{27/200+o(1)}}
\quad\text{and}\quad
\boxed{x^{9/80+o(1)}}.
\tag{16}
\]

So even the classical trilinear arbitrary-coefficient technology does not replace ABL's full quintilinear dispersion estimate in the needed range.

## 6. What kind of new theorem would actually bridge the gap

The precise missing object is no longer vague. One needs a theorem that simultaneously has all of the following features:

1. the ABL/Drappeau large-shift parameter `a1` may be as large as `x^{1+o(1)}`;
2. `q1,q2` remain the genuine Kloosterman modulus variables, *without* paying the `x^nu` geometric-length inflation caused by replacing them with `Cq1,Bq2` and then freezing the other variables;
3. arithmetic coefficients such as `mu(q1)mu(q2)` (or the exact Route019 parity coefficient after decomposition) are allowed on those modulus variables;
4. the `n1,n2,h` averaging is retained jointly, because the exponent audit above shows that discarding it is fatal by `nu=1/5`.

Schematically, the target is an **arithmetic-modulus-weighted quintilinear Kloosterman/dispersion estimate**, not an ordinary arbitrary-coefficient bilinear estimate.

The identity

\[
\mu(q)=c_q(1)=S(1,0;q)
\]

shows that the missing Möbius modulus weight can itself be viewed as a degenerate Ramanujan/Kloosterman factor. This suggests a product-of-Kloosterman or higher-rank trace-formula viewpoint, but no theorem located so far gives the exact ABL large-shift, variable-modulus, quintilinear configuration required here.

## 7. Current 2025--26 Kloosterman literature

Several recent results genuinely strengthen bilinear Kloosterman technology but do not directly fill this interface:

- Milićević--Qin--Wu, arXiv:2511.07550, prove power-saving estimates for general bilinear forms with Kloosterman sums modulo an arbitrary *fixed* modulus;
- Pascadi, arXiv:2511.08445, now published in GAFA (2026), develops non-abelian amplification for bilinear forms with composite fixed moduli;
- Blomer--Pascadi, arXiv:2607.24311, gives still stronger fixed-modulus bilinear bounds via quadratic characters.

These are important nearby technologies, but ABL's critical variables `q1,q2` are themselves the moving modulus variables inside a dispersion calculation. A separate derivation would be required to convert any of those fixed-modulus theorems into the target in Section 6.

A superficially closer 2026 preprint by Dong--Robles--Zeindler (arXiv:2601.00292) claimed a stronger arbitrary-coefficient Kloosterman-fraction bound, but the authors withdrew the claimed improvement after discovering a missing `L^2` factor (`L^5` should be `L^7`). It must not be used as an established improvement. Its v1 is useful only as a map of possible techniques.

## 8. Classification

- ABL handles shifts/residues of size comparable with `x`: **published theorem**;
- ABL Type-II allows arbitrary arithmetic coefficients on the large AP modulus: **false as stated**;
- in the critical proof, `q1,q2` become the Kloosterman modulus variables `c,d`: **verified from primary source**;
- fixed `(n1,n2,h)` phase has the exact DFI form after (2): **proved algebraically**;
- large reflected shift makes the DFI numerator larger than the DFI product length by a fixed power: **false; ratio is `x^{o(1)}`**;
- classical DFI arbitrary-coefficient theorem suffices at `nu=1/5`: **refuted by exponent audit**;
- Bettin--Chandee with the `h`-average suffices at `nu=1/5`: **refuted by exponent audit**;
- an arithmetic-modulus-weighted ABL/Drappeau quintilinear theorem would bridge this particular mismatch: **precise sufficient interface / open**;
- current fixed-modulus 2025--26 Kloosterman advances directly imply that theorem: **not established**;
- Goldbach conjecture: **open**.
