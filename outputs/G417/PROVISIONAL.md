# G417 PROVISIONAL — blind later-U1 attachment of Fouvry--Shparlinski Lemma 2.7

Date: 2026-08-30
Status: **BLIND PROVISIONAL — freeze before reading G405/Route172. Goldbach OPEN.**

## Verdict

Independently of G405 and Route172, Fouvry--Shparlinski Lemma 2.7 attaches cleanly to the later Route162 one-large/U1-type squarefree anatomy. At

\[
Q=N^{1/2},\qquad u=pr\asymp N^\beta,
\qquad P=N^\tau,\qquad R=N^{\beta-\tau},
\]

the complete tagged nonzero-frequency contribution, after restoring the exact Route125 weights, the whole-u selector, all material frequencies, and arbitrary numerator-gcd descent, is bounded by

\[
\boxed{
N^{o(1)}\left(QPR^{1/2}+Q^{5/4}P^{1/2}R\right).
}
\]

Hence the exact raw fixed-power window is

\[
\boxed{
2\beta-\frac34<\tau<1-\beta,
\qquad \beta<\frac7{12}.
}
\]

For `13/24<beta<7/12`, intersecting this with every Route162 U1-type interval produces a persistent upper collar, and after `beta=9/16` also a lower collar. From `beta>11/20` onward the U1 anatomy contains the atom `r=1`; therefore no gain depending only on the residual size can uniformly close the upper collar.

The same Lemma 2.7 has an independent analytic squarepart attachment. If

\[
u=s^2pr,\qquad S=N^\nu,
\qquad R=N^{\beta-2\nu-\tau},
\]

then after summing the squarepart variable trivially the two terms are

\[
S Q P R^{1/2},\qquad S Q^{5/4}P^{1/2}R,
\]

and the exact analytic window becomes

\[
\boxed{
2\beta-2\nu-\frac34<\tau<1-\beta,
}
\]

intersected with `0<tau<beta-2nu`. This is an analytic theorem attachment only; it does **not** justify reusing the primitive Route162 U1 survivor classification on squarepart layers.

Goldbach remains OPEN.

---

## 1. Primary source interface

Primary source:

Étienne Fouvry and Igor E. Shparlinski, **“On a ternary quadratic form over primes,”** *Acta Arithmetica* 150.3 (2011), 285--314, DOI `10.4064/aa150-3-5`.

G417 visually checked the primary PDF at printed pp.294--296. The child-owned renders are `fs2011_p294.png`, `fs2011_p295.png`, and `fs2011_p296.png`.

The paper defines

\[
\mathfrak S(a,q,\boldsymbol\beta,L,M,(M_\ell))
=\sum_{1\le\ell\le L\atop(\ell,q)=1}
\left|\sum_{1\le m\le M_\ell\atop(m,q)=1}
\beta_m e_q(a\overline{\ell m})\right|,
\]

with

- `(a,q)=1`;
- positive integer lengths `L,M`;
- arbitrary cutoffs `1<=M_l<=M`;
- one fixed finite complex sequence `beta=(beta_m)` measured only by `||beta||_infty`.

Lemma 2.7, printed p.296, requires `L,M<=q` and states

\[
\boxed{
\mathfrak S
\ll \|\boldsymbol\beta\|_\infty q^\varepsilon
\left(LM^{1/2}+q^{1/4}L^{1/2}M\right).
}
\tag{417.1}
\]

The literal source already permits the variable inner cutoffs used by G381's bounded-variation/Abel reduction. Thus the exact Route125 Fourier weight can vary with modulus, outer variable and frequency without contaminating the fixed arithmetic residual sequence.

---

## 2. Exact Route125 whole-u selector form

Let `kappa=mu*mu`. Before any prime tag, the squarefree Route125 lifted box has the form

\[
-\sum_{qb+uf=N}
\mu(q)\kappa(u)
\frac{\log b\,\log f}{\log(uf)}W(q,b,u,f),
\tag{417.2}
\]

on a smooth central/macroscopic dyadic box.

Let `G` be a deterministic union of prime dyadic cells lying a fixed distance inside the Lemma-2.7 good region. For squarefree `u`, Route158's exact selector gives

\[
\kappa(u)1_{\Omega_G(u)>0}
=-2\sum_{p\mid u,\ p\in G}
\frac{\kappa(u/p)}{\Omega_G(u)}.
\tag{417.3}
\]

Writing `u=pr` and using `p\nmid r`,

\[
\Omega_G(pr)=1+\Omega_G(r),
\]

so the theorem-facing residual sequence is exactly

\[
\boxed{
\beta_r^{(G)}
=\mu^2(r)\frac{\kappa(r)}{1+\Omega_G(r)}1_{r\asymp R}.
}
\tag{417.4}
\]

It depends only on `r` and the fixed set `G`, not on `p,q,j,N`, and

\[
\|\beta^{(G)}\|_\infty\le N^{o(1)}.
\]

This is a replacement decomposition of the exact `kappa(u)` coefficient; it does not require the older logarithmic prime-peel normalization. The remaining analytic weight in (417.2) is kept exact.

The exact squarefree condition has `p\nmid r`. To fit a fixed residual sequence, remove that moving condition before applying the theorem and subtract the artificial diagonal. Its complete physical size is

\[
\boxed{
Q R N^{o(1)}=N^{1/2+\beta-\tau+o(1)},
}
\tag{417.5}
\]

which is power-saving throughout the Lemma-2.7 raw window because

\[
\tau>2\beta-\frac34>\beta-\frac12.
\]

---

## 3. Exact Route125 weight and frequency restoration

For fixed `(q,p,r)`, solve

\[
f\equiv N\overline{pr}\pmod q.
\]

Let `Phi_{q,p,r}(x)` be the exact smooth `f=x` amplitude after substituting

\[
b=\frac{N-prx}{q},
\]

including the complete factor `log b log x/log(prx)` and all inherited smooth cutoffs. Poisson summation gives

\[
\frac1q\sum_{j\in\mathbb Z}
\widehat\Phi_{q,p,r}(j/q)
 e_q(Nj\overline{pr}).
\tag{417.6}
\]

On a fixed dyadic `r` cell, the normalized Fourier amplitude

\[
F^{-1}\widehat\Phi_{q,p,r}(j/q)
\]

has polylogarithmic sup norm plus total variation in `r`, uniformly for the material frequencies. Abel summation therefore reduces it to a maximizing partial sum, exactly encoded by the source's variable `M_l`. The arithmetic sequence remains (417.4).

Only after the inner signed absolute value is formed do we enlarge the outer prime set to all integers in the corresponding dyadic cell. This introduces no prime-power identity error.

On the central/macroscopic share

\[
F=N^{1-\beta+o(1)},
\qquad H=Q/F=N^{\beta-1/2+o(1)}.
\]

The Poisson prefactor is `F/Q=H^{-1}`. Hence restoring

\[
1\le |j|\le HN^\eta
\]

costs only `N^eta`; the larger-frequency tail is arbitrarily small by repeated integration by parts. Positive/negative frequencies cost only a constant factor. The zero mode is not an input to Lemma 2.7 and is not re-proved here.

Thus there is no uncounted polynomial frequency family.

---

## 4. Raw Lemma-2.7 window

Apply (417.1) with

\[
L=P=N^\tau,
\qquad M=R=N^{\beta-\tau},
\qquad q\asymp Q=N^{1/2}.
\]

For one q and one primitive numerator,

\[
\mathfrak S\ll N^{o(1)}
\left(P R^{1/2}+Q^{1/4}P^{1/2}R\right).
\]

Summing `q~Q`, then restoring the Route125 material-frequency family and Poisson prefactor, gives

\[
T_1\ll N^{o(1)}QPR^{1/2},
\qquad
T_2\ll N^{o(1)}Q^{5/4}P^{1/2}R.
\tag{417.7}
\]

Their exact exponents are

\[
\boxed{
E_1(\beta,\tau)=\frac12+\frac\beta2+\frac\tau2,
}
\tag{417.8}
\]

\[
\boxed{
E_2(\beta,\tau)=\frac58+\beta-\frac\tau2.
}
\tag{417.9}
\]

Therefore

\[
T_1=N^{1-\Delta_1+o(1)},
\qquad
\Delta_1=\frac{1-\beta-\tau}{2},
\]

and

\[
T_2=N^{1-\Delta_2+o(1)},
\qquad
\Delta_2=\frac{\tau-(2\beta-3/4)}{2}.
\]

The exact strict raw window is

\[
\boxed{
2\beta-\frac34<\tau<1-\beta.
}
\tag{417.10}
\]

It is nonempty exactly when

\[
\boxed{\beta<\frac7{12}.}
\]

### Source-length audit

Lemma 2.7 requires `P,R<=q`. With a fixed margin inside (417.10):

- `tau<1-beta<1/2`, so `P<Q`;
- `tau>2beta-3/4` implies
  \[
  \beta-\tau<\frac34-\beta<\frac12,
  \]
  so `R<Q`.

Thus no hidden source-length cut shrinks the raw window.

---

## 5. Exact intersection with the later Route162 U1 anatomy

Define

\[
\ell:=2\beta-\frac34,
\qquad h:=1-\beta,
\]

and retain Route162's

\[
b:=\frac32-2\beta,
\qquad d:=6\beta-\frac{11}{4}.
\]

The key exact comparisons are

\[
\ell-b=4\beta-\frac94,
\tag{417.11}
\]

\[
d-h=7\beta-\frac{15}{4},
\tag{417.12}
\]

and

\[
d=\beta\iff \beta=\frac{11}{20}.
\tag{417.13}
\]

I use “U1-type” for the one-non-tiny `u=pr` survivor template throughout `13/24<beta<7/12`; Route162's literal label U1 begins only in its high-beta finite-shape list.

### 5.1 `13/24<beta<11/20`

Route162 has

\[
b\le\tau\le d.
\]

In this range

\[
\ell<b<h<d.
\]

Therefore Lemma 2.7 deletes

\[
\boxed{b\le\tau<h}
\]

with fixed margin from the theorem upper line, while the surviving upper collar is

\[
\boxed{h\le\tau\le d.}
\tag{417.14}
\]

Its exact width is

\[
\boxed{d-h=7\beta-\frac{15}{4}.}
\tag{417.15}
\]

There is no lower open collar.

### 5.2 `11/20<beta<9/16`

Now Route162 has

\[
b\le\tau\le\beta,
\]

and

\[
\ell<b<h<\beta.
\]

Thus Lemma 2.7 deletes all the way down to `b` and leaves only

\[
\boxed{h\le\tau\le\beta,}
\tag{417.16}
\]

of width

\[
\boxed{2\beta-1.}
\tag{417.17}
\]

### 5.3 `9/16<beta<4/7`

At `beta=9/16`, equation (417.11) changes sign. For larger beta,

\[
b<\ell<h<\beta.
\]

The good interval is

\[
\boxed{\ell<\tau<h,}
\tag{417.18}
\]

and the two surviving collars are

\[
\boxed{b\le\tau\le\ell,}
\qquad
\boxed{h\le\tau\le\beta.}
\tag{417.19}
\]

Their widths are

\[
\boxed{4\beta-\frac94,}
\qquad
\boxed{2\beta-1.}
\tag{417.20}
\]

### 5.4 `4/7<beta<7/12`

Route162's literal U1 anatomy has the same prime interval

\[
b\le\tau\le\beta.
\]

The direct-FS branch separation at `4/7` changes the surrounding anatomy but not the Lemma-2.7/U1 interval algebra. The good interval remains (417.18), with the same two collars (417.19) and widths (417.20).

At

\[
\beta=\frac7{12},
\qquad \ell=h=\frac5{12},
\]

so the strict Lemma-2.7 window collapses.

---

## 6. Exact extra gain required on each failing theorem term

The upper collar is a failure of `T_1` only. Its exponent excess is

\[
\boxed{
E_1-1=\frac{\tau-(1-\beta)}2.
}
\tag{417.21}
\]

Thus a new multiplicative factor `N^{-gamma}` closes a fixed upper-collar point only if

\[
\boxed{
\gamma>\frac{\tau-(1-\beta)}2.
}
\tag{417.22}
\]

The largest required power gain across the full upper collar is

\[
\boxed{
\frac12\left(7\beta-\frac{15}{4}\right)
}
\]

for `13/24<beta<11/20`, and

\[
\boxed{\beta-\frac12}
\]

for `11/20<beta<7/12`.

The lower collar is a failure of `T_2` only. Its exponent excess is

\[
\boxed{
E_2-1=\frac{(2\beta-3/4)-\tau}{2}.
}
\tag{417.23}
\]

Hence its pointwise extra power requirement is the right side of (417.23), and the largest requirement across the whole lower collar is

\[
\boxed{2\beta-\frac98}
\tag{417.24}
\]

for `beta>9/16`.

At the raw equality lines the power excess is exactly zero, but the cited theorem still gives only `N^{1+o(1)}` there. A separate logarithmic or stronger saving would be required to reach `o(N/log N)` on those transition lines.

---

## 7. Why a residual-only gain cannot uniformly remove the upper collar

Suppose the only new gain is

\[
R^{-\sigma}=N^{-\sigma(\beta-\tau)}.
\]

Then the upper-collar condition (417.22) becomes

\[
\boxed{
\sigma>
\frac{\tau-(1-\beta)}{2(\beta-\tau)}.
}
\tag{417.25}
\]

For `13/24<beta<11/20`, the right side is finite at each fixed beta, but its maximum occurs at `tau=d` and equals

\[
\boxed{
\frac{7\beta-15/4}{2(11/4-5\beta)},
}
\tag{417.26}
\]

which tends to infinity as `beta->11/20-`.

For every

\[
\beta>\frac{11}{20},
\]

Route162's U1-type interval includes

\[
\tau=\beta,
\qquad r=1,
\qquad R=1.
\]

At that atom any residual-size gain is exactly 1, whereas `T_1` has exponent

\[
E_1(\beta,\beta)=\frac12+\beta
\]

and therefore needs the fixed power gain

\[
\boxed{N^{-(\beta-1/2)}}.
\]

So the claim is correct:

\[
\boxed{
\text{a residual-only gain cannot uniformly close the later U1 upper collar.}
}
\]

A successful uniform upper-collar mechanism must exploit the prime/modulus/phase side, or treat the `r=1` atom separately.

---

## 8. Arbitrary numerator-gcd descent

For a material nonzero frequency let

\[
K_j=Nj
\]

(up to sign), and define

\[
d=(K_j,q),\qquad q=dq',\qquad K_j=dK'_j.
\]

Since `(pr,q)=1`,

\[
\boxed{
e_q(K_j\overline{pr})
=e_{q'}(K'_j\overline{pr}),
\qquad (K'_j,q')=1.}
\tag{417.27}
\]

### Good descended layers

If `P,R<=q'`, apply Lemma 2.7 at modulus scale `Q/d`. Summing the descended q-family gives

\[
\boxed{
\frac1d QPR^{1/2}
+\frac1{d^{5/4}}Q^{5/4}P^{1/2}R.
}
\tag{417.28}
\]

For fixed `j`, the exact d-values divide `K_j`, so there are only `N^{o(1)}` of them. Their displayed negative powers give no positive family loss.

Crucially, descent is performed **after** the original Poisson formula. The Fourier prefactor remains the original `F/q`, and the material frequency family remains the original `Q/F`; neither is replaced by a hypothetical quantity based on `q'`.

### Source-bad descended layers

If

\[
q'<X:=\max(P,R),
\]

do not force the theorem. On an exact d-layer the number of descended moduli is at most `X`; taking absolute values gives

\[
\boxed{
T_{\rm bad}\ll PR\max(P,R)N^{o(1)}.
}
\tag{417.29}
\]

In the raw window:

\[
\beta+\tau<1
\]

from the upper line, and

\[
2\beta-\tau<\frac34
\]

from the lower line. Thus both possible exponents in (417.29) are strictly below 1.

Therefore numerator descent introduces no new power obstruction and does not shrink (417.10).

---

## 9. Independent analytic squarepart attachment

This derivation does **not** assume a primitive-root U1 survivor classification.

The local values of `kappa=mu*mu` are

\[
\kappa(p)=-2,
\qquad \kappa(p^2)=1,
\qquad \kappa(p^e)=0\quad(e\ge3).
\]

Hence every nonzero coefficient has a unique decomposition

\[
\boxed{
u=s^2v,\qquad s,v\text{ squarefree},\quad(s,v)=1,}
\tag{417.30}
\]

with

\[
\boxed{\kappa(u)=\kappa(v).}
\tag{417.31}
\]

Take a squarepart dyadic cell

\[
S=N^\nu,
\qquad v=pr,
\qquad P=N^\tau,
\qquad R=N^\rho,
\]

where

\[
\rho=\beta-2\nu-\tau,
\qquad 0\le\nu\le\frac\beta2.
\]

Work on the reciprocal-invertible layer `(s^2pr,q)=1`. For fixed `s`,

\[
e_q(K_j\overline{s^2pr})
=e_q(K_j\overline{s^2}\,\overline{pr}).
\tag{417.32}
\]

Since `overline{s^2}` is a unit modulo q, it does not change the gcd of the numerator with q. The exact numerator descent in Section 8 therefore applies verbatim.

For each fixed s, the residual sequence may include `1_(r,s)=1`; this does not violate the fixed-sequence interface. The exact Route125 smooth amplitude with `s^2prf` remains a bounded-variation function of `r`. Summing the s-family trivially costs `S=N^{nu+o(1)}`.

Thus the two complete theorem terms are

\[
\boxed{
T_{1,\nu}\ll S Q P R^{1/2}N^{o(1)},
}
\tag{417.33}
\]

\[
\boxed{
T_{2,\nu}\ll S Q^{5/4}P^{1/2}R N^{o(1)}.
}
\tag{417.34}
\]

Their exact N-exponents are

\[
\boxed{
E_{1,\nu}=\frac12+\frac\beta2+\frac\tau2,
}
\tag{417.35}
\]

and

\[
\boxed{
E_{2,\nu}=\frac58+\beta-\nu-\frac\tau2.
}
\tag{417.36}
\]

Therefore the squarepart analytic raw window is

\[
\boxed{
2\beta-2\nu-\frac34<\tau<1-\beta,
}
\tag{417.37}
\]

subject to the physical factorization condition

\[
0<\tau<\beta-2\nu.
\]

Equivalently, positive-power prime cells satisfy

\[
\boxed{
\max\left(0,2\beta-2\nu-\frac34\right)
<\tau<
\min\left(\beta-2\nu,1-\beta\right).
}
\tag{417.38}
\]

The squarepart variable lowers only the failing line of the second Lemma-2.7 term; it does not change the upper line `tau<1-beta`.

### Squarepart source and correction ledger

The upper line gives `P<Q`. The lower line gives

\[
\rho<\frac34-\beta<\frac12,
\]

so `R<Q`.

Removing the moving `p\nmid r` restriction creates a diagonal of size

\[
\boxed{
SQR=N^{1/2+\beta-\nu-\tau+o(1)}.
}
\tag{417.39}
\]

The raw lower line is stronger than the diagonal-saving condition because

\[
\left(2\beta-2\nu-\frac34\right)
-\left(\beta-\nu-\frac12\right)
=\beta-\nu-\frac14>0
\]

for `nu<=beta/2`, `beta>1/2`.

Source-bad descended layers are bounded by

\[
\boxed{
S PR\max(P,R)N^{o(1)}.
}
\tag{417.40}
\]

Its P-side exponent is `<1-nu` from the upper line; its R-side exponent is `<3/4-nu` from the lower line. Hence numerator descent again creates no new power obstruction.

### Selector scope on squareparts

The exact selector may be applied to theorem-good prime divisors of the **squarefree kernel v**, not to the squared-prime support s. For each fixed s the residual sequence can be written

\[
\boxed{
\mu^2(r)1_{(r,s)=1}
\frac{\kappa(r)}{1+\Omega_G(r)},
}
\tag{417.41}
\]

which remains a legal fixed sequence. Thus any squarepart cell whose squarefree kernel contains a theorem-good prime can be assigned to such a tag analytically.

But this does not classify all squarepart survivors. In particular, one may not copy the primitive Route162 statements `u=pr`, `r<=N^a`, or the primitive U1/M1/M2 list onto `u=s^2v`: squared primes consume exponent `2nu` and are outside the same selector. A separate squarepart anatomy theorem would be required.

---

## 10. Fixed-N and theorem-family audit

- The Goldbach target N remains fixed throughout.
- Lemma 2.7 is uniform in each primitive numerator; no N-average is introduced.
- Exact numerator descent repairs nonprimitive `Nj` without changing the physical Poisson normalization.
- The theorem's arbitrary fixed inner coefficient is compatible with the selector residual and with fixed-s coprimality factors.
- Full material nonzero-frequency restoration costs only `N^eta`; the Fourier tail is negligible.
- The source length requirements are explicitly checked, including descended-modulus bad layers.
- The whole-u selector costs only logarithmically many good prime cells and no `omega(u)` multiplicity factor.
- The raw equality lines have no fixed-power saving from bare Lemma 2.7.
- No primitive U1 anatomy is silently asserted for squarepart layers.

---

## 11. Provisional classification

- FS Lemma 2.7 statement/interface: **literature, primary visually checked**;
- exact primitive raw window (417.10): **proved_lemma**;
- later-U1 intersections and collars: **proved_lemma**;
- exact extra-gain ledger: **proved_lemma**;
- residual-only uniform upper-collar closure: **refuted** by the exact `r=1` atom;
- exact Route125 weight/frequency interface: **proved from certified G381 mechanism**;
- whole-u selector restoration: **proved from certified Route158**;
- arbitrary numerator-gcd descent: **proved_lemma**;
- squarepart analytic window (417.37)/(417.38): **proved_lemma** on reciprocal-invertible squarepart cells;
- primitive Route162 U1 survivor classification on squareparts: **not claimed / unresolved**;
- complete H5: **open**;
- Goldbach conjecture: **OPEN**.

`CHECKER.py` passes exact rational/algebraic checks for the raw window, every stated breakpoint/collar width, both gain formulas, finite modular numerator descent, the kappa squarepart decomposition, and the squarepart source/bad-descent inequalities.

## Blind fence

At the moment this PROVISIONAL was written, **no file under `outputs/G405` and no Route172/G405-derived synthesis had been read**. The next legal step is to freeze and hash this file, then unblind for hostile comparison.
