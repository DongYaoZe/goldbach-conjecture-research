# G366 RESULT — reopening Fouvry–Shparlinski/Vaughan with the signed residual

Date: 2026-08-30  
Durable child: `goldbach-g366-260830`  
Logical session: `s_a212199e9456c41ac6e4132f`

## Verdict

**POSITIVE COMPONENT LEMMA, WITH A PRECISE REMAINING COLLAR. Goldbach remains OPEN.**

The linear residual-family loss in Route143/146 is **not forced by Fouvry–Shparlinski Theorem 3.3**. It is introduced earlier, when one freezes the Route139 residual factor `r`, rewrites

\[
e_q(K_q\overline{rp})=e_q((K_q\bar r)\bar p),
\]

and then applies

\[
\max_{(a,q)=1}\left|\sum_p(\log p)e_q(a\bar p)\right|
\]

separately for each `r`. At that point the `r` sign is irreversibly lost and restoring the family costs essentially `R`.

Reopening the proof of Fouvry–Shparlinski instead shows that after Vaughan decomposition the paper reaches bilinear reciprocal sums with an **arbitrary bounded coefficient sequence** in one variable. The Route139 coefficient `\kappa(r)` can legally occupy that slot before the modulus maximum and absolute values. In the longer Vaughan ranges one can do better and merge the residual with the Vaughan variable,

\[
t=rm,
\qquad
\gamma_t=\sum_{rm=t}\kappa(r)\beta_m,
\]

for which

\[
|\gamma_t|\le (\tau*\tau)(t)=d_4(t)\ll_\varepsilon t^\varepsilon.
\]

Thus the signed residual can be retained jointly with the prime variable without paying a linear `R` count.

For the primitive squarefree lower-prime Route146 cell, write

\[
RP=Q^{1+h},\qquad P=Q^\sigma,\qquad R=Q^{1+h-\sigma},
\]

where, in the parent notation `Q=N^{1/2}`, `M=N^\beta`, `P=N^\tau`,

\[
h=2\beta-1,
\qquad
\sigma=2\tau.
\]

Then the reopened Fouvry–Shparlinski/Vaughan proof gives a fixed power saving on the smooth/dyadically separated joint `p\times r` family whenever

\[
\boxed{0<h<\frac1{12},\qquad 7h<\sigma<1-3h}
\tag{G366.1}
\]

with fixed positive distance from the boundary. Equivalently,

\[
\boxed{
\frac12<\beta<\frac{13}{24},
\qquad
7\beta-\frac72<\tau<2-3\beta.
}
\tag{G366.2}
\]

This is a genuine theorem-facing improvement over applying Theorem 3.3 to `p` alone and restoring `r` absolutely.

At the old complete Bettin–Chandee wall `\beta=10/19`, (G366.2) becomes

\[
\boxed{\frac7{38}<\tau<\frac8{19}.}
\tag{G366.3}
\]

In particular the Route146 bottom scale `\tau=1/4` lies safely inside this window. The theorem therefore gives a real lower-prime collar beyond the black-box normalization.

This does **not** prove the whole `P<Q` region. The present proof still leaves dyadic collars where the residual cannot simultaneously be kept inside an admissible Fouvry–Shparlinski double-sum variable and produce enough saving. It also does not handle nonprimitive phase descent, the Route139 squarepart/`u=1` layers, or all remaining H5 anatomy. Route135's zero mode stays closed and is not reopened. DRZ arXiv:2601.00292 v1 is not used.

---

## 1. Primary theorem interface, checked at proof level

Primary source:

É. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. **150.3** (2011), 285–314, DOI 10.4064/aa150-3-5. Cached primary PDF SHA-256:

`DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF`.

The relevant source locations are:

- Lemma 2.3, printed p.294: averaged Cayley reciprocal-energy count;
- Lemma 2.4, printed p.295: double reciprocal exponential sum with an arbitrary coefficient sequence `beta` controlled only through `||beta||_infty`;
- Corollary 2.6, printed pp.295–296: modulus-average consequence of Lemmas 2.3 and 2.4;
- Lemma 2.7, printed p.296: complementary double-sum estimate;
- Vaughan decomposition (3.4), printed p.298, and its reuse with a different `(U,V)` in §3.5;
- Theorem 3.3 and proof, printed pp.301–303.

Their prime reciprocal sum is

\[
S_q(a;x)=\sum_{x<p\le 2x\atop(p,q)=1}e_q(a\bar p),
\]

with arbitrary integer modulus `q>=2`. Theorem 3.3 states, uniformly for `1<=x<=Q^{3/2}`,

\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_\varepsilon
\left(Q^{13/10}x^{3/5}+Q^{13/12}x^{5/6}\right)Q^\varepsilon.
}
\tag{G366.4}
\]

The averaging variable is **the modulus `q`**, while the numerator is maximized separately for each modulus. There is no target or shift averaging, so the theorem is compatible with a fixed adversarial even `N` provided the Route125 phase numerator is primitive.

The crucial proof-level point is that Theorem 3.3 does not start with the prime maximum as an indivisible black box. It first replaces the prime sum by a `Lambda` sum and uses Vaughan's identity. Its `W2,W3,W4` pieces are then bounded through double reciprocal sums of the form

\[
\mathcal S(a,q;L,M,\beta)
=
\sum_{\ell\le L\atop(\ell,q)=1}
\left|
\sum_{m\le M_\ell\atop(m,q)=1}
\beta_m e_q(a\overline{\ell m})
\right|,
\tag{G366.5}
\]

where `1<=M_ell<=M` and `beta` is **arbitrary** apart from its sup norm. This is the legal insertion point for the residual sign.

---

## 2. A stronger averaged form already contained in Lemmas 2.3–2.4

Fouvry–Shparlinski state Corollary 2.6 using only the last of the three alternatives in Lemma 2.4. For the joint residual problem it is useful to retain the first, symmetric alternative.

Lemma 2.4 gives

\[
\mathcal S
\ll_\varepsilon
\|\beta\|_\infty q^\varepsilon
q^{1/8}L^{1/2}M^{1/2}
J_L(q)^{1/8}J_M(q)^{1/8},
\]

and Lemma 2.3 gives

\[
\sum_{q\sim Q}J_K(q)
\ll_\varepsilon (K^2Q+K^4)K^\varepsilon.
\]

Applying Hölder over `q` yields the following direct consequence.

### Lemma G366-A — symmetric averaged FS double sum

For `L,M<=Q`,

\[
\boxed{
\begin{aligned}
\sum_{q\sim Q}\max_{(a,q)=1}\mathcal S(a,q;L,M,\beta)
\ll_\varepsilon \|\beta\|_\infty Q^\varepsilon
\big(&Q^{9/8}(LM)^{3/4}\\
&+Q L^{3/4}M
+Q L M^{3/4}
+Q^{7/8}LM\big).
\end{aligned}
}
\tag{G366.6}
\]

This is **proved_lemma** from the two printed FS lemmas, not a new literature assumption. The four terms simply come from expanding

\[
(L^2Q+L^4)^{1/8}(M^2Q+M^4)^{1/8}.
\]

The published Corollary 2.6 remains useful in the asymmetric grouped range:

\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}\mathcal S
\ll_\varepsilon \|\beta\|_\infty Q^\varepsilon
\left(Q^{5/4}L^{1/2}M^{3/4}+QLM^{3/4}\right).
}
\tag{G366.7}
\]

---

## 3. Exact place where the Route146 `R` loss occurs

The Route139 prime peel in the primitive squarefree layer has, schematically,

\[
\sum_{q\sim Q} \omega_q
\sum_{r\sim R}\kappa(r)
\sum_{p\sim P}(\log p)
 e_q(K_q\overline{rp}),
\tag{G366.8}
\]

with `|omega_q|<=1` harmless for an upper bound and `(K_q,q)=1` in the primitive cell.

If `r` is fixed first, then

\[
K_q\overline{rp}\equiv (K_q\bar r)\bar p\pmod q.
\]

The maximum in Theorem 3.3 is then taken over the numerator `K_q\bar r`; after this maximum, the values belonging to different `r` have lost all relation. Triangle restoration gives

\[
\sum_{r\sim R}|\kappa(r)|
\asymp R(\log R)^{O(1)},
\]

which is exactly the Route146 black-box ledger.

Thus the loss occurs **before** the theorem, at

\[
\sum_r\kappa(r)T_q(K_q\bar r)
\longrightarrow
\sum_r|\kappa(r)|\max_a|T_q(a)|.
\tag{G366.9}
\]

It is not an intrinsic feature of the Cayley/Vaughan proof.

---

## 4. Keep `r` through Vaughan

Replace the prime sum by the corresponding dyadic/smooth `Lambda` sum. Proper prime powers contribute at most

\[
QRP^{1/2+o(1)}
=Q^{2+h-\sigma/2+o(1)},
\]

which is `o(Q^2)` in the window below because `sigma>7h>2h`.

The forbidden Route139 diagonal `p|r` may also be restored and removed separately. On squarefree residual support its total cost is

\[
Q R Q^{o(1)}=Q^{2+h-\sigma+o(1)}=o(Q^2).
\]

Thus it is legal to run Vaughan on a prime-variable sum with only the coprimality conditions needed for the reciprocal phase modulo `q`.

Let

\[
P=Q^\sigma,
\qquad
R=Q^{1+h-\sigma}.
\]

Use Vaughan parameters

\[
U=Q^c,
\qquad
V=Q^\zeta,
\tag{G366.10}
\]

where `zeta>0` is arbitrarily small compared with the fixed exponent margins and `c` will be chosen below. The source itself uses the same decomposition (3.4) with different choices of `U,V` in §§3.2 and 3.5; the usual Vaughan coefficient in `W4` obeys `|beta_m|<=tau(m)`.

### 4.1 `W1`

Keeping the residual family and estimating only this short piece trivially costs

\[
Q R U (\log Q)^{O(1)}
=Q^{2+h-\sigma+c+o(1)}.
\tag{G366.11}
\]

So `W1` is harmless if `c<sigma-h`.

### 4.2 `W2` and `W3`: use `r` directly as an FS variable

For a dyadic Vaughan variable `n~Q^ell`, the other factor has length

\[
M_0\asymp P/Q^\ell=Q^{\sigma-\ell}.
\]

Fixing `n` and applying Lemma G366-A to the double reciprocal variables `(m,r)`, with coefficient

\[
\beta_r=\kappa(r)1_{r\sim R},
\qquad
\|\beta\|_\infty\ll Q^\varepsilon,
\]

then restoring the `Q^ell` possible `n`, gives four Q-exponents

\[
\boxed{
\begin{aligned}
D_1(\ell)&=\frac{15}{8}+\frac34h+\frac14\ell,\\
D_2(\ell)&=2+h-\frac14\sigma+\frac14\ell,\\
D_3&=\frac74+\frac34h+\frac14\sigma,\\
D_4&=\frac{15}{8}+h.
\end{aligned}}
\tag{G366.12}
\]

All are `<2` when

\[
\ell<\frac{1-6h}{2},
\qquad
\ell<\sigma-4h,
\qquad
\sigma<1-3h,
\qquad
h<1/8.
\tag{G366.13}
\]

This is the first genuine residual saving. The `r` family has entered with Cayley exponents rather than linearly.

The same estimate handles `W3`; its logarithmic coefficient is removed by the same partial-summation mechanism used by Fouvry–Shparlinski on printed p.303.

### 4.3 `W4`: merge the residual with the Vaughan coefficient

For a dyadic `n~Q^ell`, write the other Vaughan variable as `m`. After smooth dyadic separation set

\[
t=rm,
\qquad
\gamma_t=\sum_{rm=t}\kappa(r)\beta_m.
\]

Because `|kappa(r)|<=tau(r)` on the squarefree residual support and `|beta_m|<=tau(m)`, one has

\[
|\gamma_t|\le d_4(t)\ll_\varepsilon Q^\varepsilon.
\tag{G366.14}
\]

The combined length is

\[
T\asymp \frac{RP}{Q^\ell}=Q^{1+h-\ell}.
\]

As soon as `ell>h`, one has `T<Q`, so published Corollary 2.6 applies to `(n,t)`. It gives

\[
Q^\varepsilon\left[
Q^{5/4}(RP)^{3/4}Q^{-\ell/4}
+Q(RP)^{3/4}Q^{\ell/4}
\right],
\]

with Q-exponents

\[
\boxed{
G_1(\ell)=2+\frac34h-\frac14\ell,
\qquad
G_2(\ell)=\frac74+\frac34h+\frac14\ell.
}
\tag{G366.15}
\]

Thus grouped `W4` saves whenever

\[
\boxed{3h<\ell<1-3h.}
\tag{G366.16}
\]

This is the key normalization gain: `r` no longer costs a factor `R`; it is part of one divisor-bounded FS coefficient variable.

---

## 5. Choosing the Vaughan split

We need `W2` to remain in the direct range through `ell<=c+zeta`, while `W4` starts in the grouped range at `ell>c`.

Ignoring an arbitrarily small fixed `zeta`, it is enough to choose

\[
3h<c<\min\left(\sigma-4h,\frac{1-6h}{2}\right)
\tag{G366.17}
\]

and also

\[
\sigma<1-3h.
\]

Such a `c` exists precisely under the clean sufficient conditions

\[
\boxed{
h<\frac1{12},\qquad \sigma>7h,\qquad \sigma<1-3h.
}
\tag{G366.18}
\]

With fixed margin, choose `zeta` smaller than every gap in (G366.17). Then `UV<P`, every FS variable in the uses above is at most `Q`, and each `W_i` is `O(Q^{2-delta})` for some fixed `delta>0`.

For example one may take

\[
c=\frac12\left[3h+\min\left(\sigma-4h,\frac{1-6h}{2}\right)\right]
\tag{G366.19}
\]

before subtracting a tiny smoothing slack. The explicit power margin is the minimum of

\[
\frac{1-6h-2c}{8},\quad
\frac{\sigma-4h-c}{4},\quad
\frac{1-3h-\sigma}{4},\quad
\frac18-h,\quad
\frac{c-3h}{4},\quad
\sigma-h-c,
\tag{G366.20}
\]

minus the arbitrarily small `epsilon,zeta` losses. All are positive under a fixed-margin form of (G366.18).

This proves the announced component theorem.

---

## 6. Legal theorem statement

### Theorem G366-B — smooth joint reciprocal-prime × residual collar

Fix `eta>0`. Let

\[
RP=Q^{1+h},\qquad P=Q^\sigma,
\qquad R=Q^{1+h-\sigma},
\]

with

\[
0<h\le\frac1{12}-\eta,
\qquad
7h+\eta\le\sigma\le1-3h-\eta.
\]

Let `c_r` be supported on `r~R`, `(r,q)=1`, and satisfy `|c_r|<<_epsilon r^epsilon`; in particular one may take the Route139 squarefree residual `c_r=kappa(r)`. Let the prime and residual cutoffs be fixed smooth dyadic weights, or any uniformly bounded finite/Mellin superposition of separated dyadic weights of the kind produced by Route125 smooth separation. Then there exists `delta=delta(eta)>0` such that

\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}
\left|
\sum_{r\sim R}c_r
\sum_{p\sim P\atop(p,q)=1}
(\log p)W(p,r,q)
e_q(a\overline{rp})
\right|
\ll_{\eta,\varepsilon,W}Q^{2-\delta+\varepsilon}.
}
\tag{G366.21}
\]

Here the permitted `q` dependence of `W` is only through uniformly controlled smooth amplitudes removable by partial/Mellin summation; no target average is used. The numerator `a` may vary adversarially with `q`, because the theorem already takes the primitive maximum.

**Status:** `proved_lemma` for the stated smooth/dyadically separated model, using the printed Fouvry–Shparlinski Lemmas 2.3/2.4, Corollary 2.6, and Vaughan decomposition. Application to any larger Route125 expression requires first verifying that its amplitude has been reduced to this stated smooth separated class and that the phase numerator is primitive.

---

## 7. Translation to Route146 exponents

Put

\[
Q=N^{1/2},\qquad M=N^\beta,\qquad
P=N^\tau.
\]

Then

\[
h=2\beta-1,
\qquad \sigma=2\tau.
\]

Condition (G366.18) becomes

\[
\frac12<\beta<\frac{13}{24},
\qquad
\boxed{7\beta-\frac72<\tau<2-3\beta.}
\tag{G366.22}
\]

At `beta=10/19`,

\[
h=\frac1{19},
\]

so

\[
\frac7{38}<\tau<\frac8{19}.
\]

For `tau=1/4`, one can choose for example

\[
c=\frac{17}{76},
\]

and the smallest displayed Q-exponent margin in (G366.20) is positive (`5/304` for this convenient split). Thus the bottom Route146 test cell has a genuine fixed-power joint saving rather than merely the hypothesized `R^{-29/105}` gain.

The exact numerical margin is not strategically important; the structural point is that the residual has ceased to be a restored family count.

---

## 8. What remains obstructed

This child does **not** produce a whole lower-prime theorem.

### 8.1 Lower-side proof gap

If `sigma<=7h`, there is no choice of Vaughan split `c` satisfying simultaneously

\[
c>3h
\]

for the grouped `W4` use and

\[
c<\sigma-4h
\]

for the symmetric direct `W2` use. A dyadic transition region therefore remains in which the present Cayley-energy estimates do not both admit the required lengths and save enough power.

This is an **exact obstruction of the present reopened FS argument**, not a proof that a stronger use of Lemma 2.4 or a different theorem cannot do better.

### 8.2 Upper-side proof gap

If `sigma>=1-3h`, the term

\[
Q(RP)^{3/4}L^{1/4}
\]

in the grouped Corollary 2.6 estimate can reach the `Q^2` target. Thus the current joint argument also stops before all of `P<Q`. Separate upper-prime technology or a sharper double-sum estimate is still required.

### 8.3 Arithmetic layers not covered

The theorem above is deliberately only the **primitive squarefree lower-prime cell**. It does not certify:

1. nonprimitive phase descent `(K_q,q)>1` with its changed modulus scale;
2. squarepart variables `v`, nontrivial gcd layers, or their full family recombination;
3. the `u=1` squarepart-only layer;
4. all-small-prime peel sectors outside the stated `p~P` collar;
5. a complete H5 box, or the full Route118/Goldbach master core.

These exclusions are essential. Partial anatomy is not a whole-box theorem.

---

## 9. Classification

| Claim | G366 classification |
|---|---|
| FS Theorem 3.3 statement/range/modulus average | **literature, primary checked** |
| Lemma 2.4 has arbitrary bounded coefficient slot | **literature, primary checked** |
| Lemma G366-A symmetric modulus-average form | **proved_lemma from FS Lemmas 2.3/2.4** |
| Route146 linear `R` loss is intrinsic to FS theorem | **refuted** |
| loss occurs when `r` is frozen before `max_a |.|` | **proved structural diagnosis** |
| direct insertion `beta_r=kappa(r)` before max/absolute values | **legal** |
| grouped coefficient `gamma_t=sum_{rm=t}kappa(r)beta_m` is divisor-bounded | **proved_lemma** |
| joint collar `h<1/12`, `7h<sigma<1-3h` | **proved_lemma for stated smooth/separated model** |
| at `beta=10/19`, `tau=1/4` lies in the joint collar | **proved exponent check** |
| theorem covers all `P<Q` | **NO** |
| nonprimitive/full gcd/squarepart H5 recombination | **OPEN / not claimed** |
| Route135 zero mode | **already closed; not reopened** |
| DRZ 2601.00292 v1 | **not used / unusable per task** |
| Goldbach conjecture | **OPEN** |

## Bottom line

The requested proof reopening is productive. Fouvry–Shparlinski's modulus maximum does not force one to destroy the Route139 residual sign before Vaughan. Their actual proof has a weighted reciprocal-bilinear stage in which `kappa(r)` can be inserted legally, and after a product regrouping `r` can be merged with the Vaughan coefficient while remaining divisor-bounded.

This yields a genuine fixed-target joint `p x kappa(r)` theorem on a nontrivial `P<Q` collar, including the important `beta=10/19, tau=1/4` cell. The obstruction has therefore moved: it is no longer “FS inevitably costs the full R family,” but rather the uncovered dyadic collars where the available Lemma 2.4/Corollary 2.6 exponent and length constraints fail to overlap, together with the unaudited nonprimitive/squarepart layers.

Goldbach remains OPEN.
