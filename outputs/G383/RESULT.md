# G383 RESULT — nonprimitive descent costs no new exponent region for the direct FS Lemma-2.4 component

Date: 2026-08-30
Durable child: `goldbach-g383-260830`

## Verdict

**Positive descent-transfer lemma, with strict scope.**

For the exact Route149 root component already reduced to the Fouvry–Shparlinski Lemma 2.4 double-reciprocal class, the nonprimitive phase

\[
e_q(Nj\overline{rp})
\]

can be descended with

\[
d=(Nj,q),\qquad q'=q/d,
\]

without introducing a polynomial divisor-family loss and without shrinking either of the two Route149 fixed-power windows.

More precisely, write

\[
Q=N^{1/2},\qquad PR=M=Q^{1+h},\qquad P=Q^\sigma,
\qquad R=Q^{1+h-\sigma},
\]

and let the material Poisson frequency length be

\[
H\asymp M/Q=Q^h.
\]

For every fixed nonzero frequency `j` and every modulus `q~Q`, put

\[
d=(Nj,q),\qquad q'=q/d,\qquad K'=Nj/d.
\]

Then `(K',q')=1` and, for every `(rp,q)=1`,

\[
\boxed{
e_q(Nj\overline{rp})=e_{q'}(K'\overline{rp}).
}
\tag{1}
\]

Split the descent at

\[
D_*\asymp \frac{Q}{\max(P,R)}.
\]

For `d<=D_*`, both physical lengths still satisfy `P,R<=q'` up to harmless fixed dyadic constants, so primary Fouvry–Shparlinski Lemma 2.4 applies at modulus scale `Q/d`. Summing Lemma 2.4 with Lemma 2.3 gives the two legal modulus-average bounds

\[
B_A(X)
:=X^{5/4}P^{1/2}R^{3/4}+XPR^{3/4},
\tag{2}
\]

\[
B_B(X)
:=X^{5/4}P^{3/4}R^{1/2}+XP^{3/4}R.
\tag{3}
\]

At `X=Q/d` their terms acquire `d^{-5/4}` or `d^{-1}`. Since `d|Nj`, the complete good-descent family satisfies

\[
\frac1H\sum_{j\ll H(\log N)^C}
\sum_{d\mid Nj,\ d\le D_*}B_A(Q/d)
\ll N^{o(1)}B_A(Q),
\tag{4}
\]

and identically with `B_B`. Thus the divisor family costs only `N^{o(1)}`; there is no polynomial `d` loss.

For `d>D_*`, Lemma 2.4 need not be legal because one physical variable can exceed `q'`. Isolating this exact gcd sector first and then estimating it trivially gives

\[
\boxed{
T_{\rm bad}\ll
M\max(P,R)N^{o(1)}.
}
\tag{5}
\]

In `Q`-exponents this is

\[
Q^{1+h+\max(\sigma,1+h-\sigma)+o(1)},
\]

so it is power-saving against the root target `N=Q^2` whenever

\[
\boxed{2h<\sigma<1-h.}
\tag{6}
\]

Both direct-FS windows lie strictly inside (6):

\[
\boxed{3h<\sigma<1-3h}
\tag{7}
\]

and

\[
\boxed{4h<\sigma<1-2h}.
\tag{8}
\]

Therefore the direct Lemma-2.4 candidate region is unchanged by arbitrary nonprimitive gcd descent:

\[
\boxed{
\tau\in(3\beta-3/2,\,2-3\beta)
\cup(4\beta-2,\,3/2-2\beta),
\qquad 1/2<\beta<7/12,
}
\tag{9}
\]

with fixed positive distance from every boundary.

The proof is pointwise in the fixed even target `N`. It does not require `(N,q)=1`; factors of the gcd `d=(Nj,q)` coming from the fixed target are included in exactly the same divisor split. Thus, **for this exact Route149 root reciprocal component**, static nonreduced numerator factors do not create a new exponent obstruction either.

This does **not** certify the other pending Route149 promotion blockers: the exact Route125 weight-to-Lemma-2.4 reduction, all squarepart/repeated-prime anatomy, whole-box recombination, or the all-small sector. It proves only that once a root component is legitimately in the stated FS double-sum class, numerator primitivity is no longer an additional scope gap.

Goldbach remains **OPEN**.

---

## 1. Exact descent identity and gcd bookkeeping

At the Route125/139 root one has the reciprocal phase

\[
e_q(Nj\overline{rp}),\qquad q\asymp Q,
\]

where the reciprocal support imposes `(rp,q)=1`. In the more general Route125 gcd notation the numerator is `(N/g)j` times factors invertible modulo `q=a_0`; hence the same argument uses

\[
d=((N/g)j,q).
\]

G383 states the exponent theorem only for the Route148/149 root `g=1`.

Let

\[
d=(Nj,q),\quad q=dq',\quad Nj=dK'.
\]

By the definition of the gcd,

\[
(K',q')=1.
\]

If `x` is coprime to `q`, its inverse modulo `q` reduces to its inverse modulo `q'`, so

\[
\frac{Nj\,\bar x_q}{q}
=
\frac{K'\,\bar x_q}{q'}
\equiv
\frac{K'\,\bar x_{q'}}{q'}\pmod1.
\]

This proves (1).

Because the physical `a`-variable has coefficient `mu(a)`, the root modulus `q` is squarefree on nonzero support. Hence for `d|q`, `(d,q')=1`. The original restriction `(rp,q)=1` is the conjunction

\[
(rp,q')=1,\qquad (rp,d)=1.
\]

The extra `d`-coprimality does not break the FS interface:

- for the inner residual variable it is absorbed into the allowed coefficient as `kappa(r)1_{(r,d)=1}`;
- for the peeled-prime outer variable it is only a restriction of the outer set, while the primary FS sum already takes an absolute value of the inner sum before summing over the outer variable, so enlarging the outer set is legal;
- logarithmic/smooth factors cost only the already allowed `N^{o(1)}` after the controlled tensor/Mellin reduction assumed by Route149.

No target average over `N` is introduced.

---

## 2. Primary source interface

Primary source independently inspected and visually checked:

E. Fouvry and I. E. Shparlinski, **“On a ternary quadratic form over primes,” Acta Arith. 150.3 (2011), 285–314**.

Cached primary PDF SHA-256:

`dff49b00d5e506a73ecfeab2fd4ab3ccfdc8ed6f5774c939538ebfedae707cff`

### Lemma 2.3, printed p.294

For `K,Q>=1`,

\[
\sum_{q\sim Q}J_K(q)
\ll (K^2Q+K^4)K^\varepsilon.
\tag{10}
\]

### Lemma 2.4, printed p.295

The paper defines

\[
\mathfrak S(a,q,\beta,L,M,(M_\ell))
=
\sum_{\ell\le L\atop(\ell,q)=1}
\left|
\sum_{m\le M_\ell\atop(m,q)=1}
\beta_m e_q(a\overline{\ell m})
\right|,
\]

where `(a,q)=1`, `1<=M_ell<=M`, and `beta_m` is an arbitrary complex sequence with norm `||beta||_infty`. Under

\[
L,M\le q,
\]

Lemma 2.4 gives

\[
\mathfrak S
\ll
\|\beta\|_\infty q^\varepsilon
\min\left\{
q^{1/8}L^{1/2}M^{1/2}J_L(q)^{1/8}J_M(q)^{1/8},
q^{1/4}L^{3/4}J_M(q)^{1/4},
q^{1/4}M^{3/4}J_L(q)^{1/4}
\right\}.
\tag{11}
\]

The fact that the modulus can be composite is explicit in the source discussion.

For G383, put outer length `L=P` and inner length `M=R`, preserving `kappa(r)` in the arbitrary inner coefficient slot.

Summing the third branch of (11) over `q~X`, using Hölder and (10), gives (2). Summing the second branch gives (3). No theorem beyond the primary Lemmas 2.3–2.4 is needed for the descent ledger.

---

## 3. Good descent family: exact summation over `d`

Fix a material frequency `j`. For each divisor layer

\[
d=(Nj,q),
\]

write `q=dq'`. Then `q'~Q/d` and the descended numerator is primitive modulo `q'`.

If

\[
d\le D_*\asymp Q/\max(P,R),
\]

then `P,R<=q'` after harmless fixed dyadic slack. For fixed `j,d`, enlarge the resulting `q'` subset to the full dyadic modulus family `q'~Q/d`; the FS summand is nonnegative after the inner absolute value, so this enlargement is legal.

Applying (2) at `X=Q/d` gives

\[
B_A(Q/d)
=d^{-5/4}Q^{5/4}P^{1/2}R^{3/4}
+d^{-1}QPR^{3/4}.
\tag{12}
\]

Likewise

\[
B_B(Q/d)
=d^{-5/4}Q^{5/4}P^{3/4}R^{1/2}
+d^{-1}QP^{3/4}R.
\tag{13}
\]

The Poisson prefactor at the root is

\[
\frac{N}{AM}=\frac{Q}{M}=H^{-1},
\]

and the number of material frequencies is `H(log N)^{O(1)}`. Therefore

\[
T_{\rm good,A}
\ll
\frac1H
\sum_{j\ll H(\log N)^C}
\sum_{d\mid Nj}
B_A(Q/d).
\]

Uniformly for these `j`, the ordinary divisor bound gives

\[
\sum_{d\mid Nj}d^{-5/4}=O(1),
\qquad
\sum_{d\mid Nj}d^{-1}\le\tau(Nj)=N^{o(1)}.
\]

Hence (4) follows. The identical argument gives

\[
T_{\rm good,B}\ll N^{o(1)}B_B(Q).
\tag{14}
\]

This is the key family-count point: there is **no factor `D_*` and no factor `H`** left after the exact divisor and Poisson ledgers are restored.

---

## 4. Bad descent family: direct bound is already power-saving

Suppose

\[
d>D_*.
\]

For fixed `j,d`, the number of possible `q=dq'~Q` is

\[
O(Q/d+1).
\]

After isolating this exact gcd sector, use the trivial bound on the signed residual/primes:

\[
\sum_{p\sim P}(\log p)
\sum_{r\sim R}|\kappa(r)|
\ll PR\,N^{o(1)}=M N^{o(1)}.
\]

Thus

\[
T_{\rm bad}
\ll
\frac{M N^{o(1)}}{H}
\sum_{j\ll H(\log N)^C}
\sum_{d\mid Nj,\ d>D_*}(Q/d+1).
\]

Since

\[
\sum_{d\mid Nj,\ d>D_*}\frac1d
\le \frac{\tau(Nj)}{D_*}
=N^{o(1)}D_*^{-1},
\]

one gets

\[
T_{\rm bad}
\ll
N^{o(1)}\left(\frac{QM}{D_*}+M\right)
\ll
M\max(P,R)N^{o(1)},
\]

which is (5).

No cancellation is assumed in this bad branch. The absolute estimate is legal because the branch was first separated exactly by the gcd `d` and the resulting positive upper bound itself has a fixed power saving in the region below.

---

## 5. Exponent ledger

Write

\[
P=Q^\sigma,
\qquad
R=Q^{1+h-\sigma}.
\]

### FS branch A

The two terms of `B_A(Q)` have `Q`-exponents

\[
2+\frac{3h-\sigma}{4},
\qquad
2+\frac{\sigma+3h-1}{4}.
\]

Both are `<2` by fixed margin exactly when

\[
\boxed{3h<\sigma<1-3h.}
\]

### FS branch B

The two terms of `B_B(Q)` have exponents

\[
2+\frac{\sigma+2h-1}{4},
\qquad
2+\frac{4h-\sigma}{4}.
\]

Both are `<2` exactly when

\[
\boxed{4h<\sigma<1-2h.}
\]

### Bad descent

The exponent of (5) is

\[
1+h+\max(\sigma,1+h-\sigma).
\]

It is `<2` exactly when

\[
\boxed{2h<\sigma<1-h.}
\]

For `h>0`,

\[
(3h,1-3h)\subset(2h,1-h),
\]

and

\[
(4h,1-2h)\subset(2h,1-h).
\]

Thus the descent-trivial branch is automatically power-saving everywhere either FS branch is power-saving.

Converting by

\[
h=2\beta-1,\qquad \sigma=2\tau,
\]

recovers (9). The bad-descent bound becomes

\[
\boxed{
T_{\rm bad}\ll
N^{\beta+\max(\tau,\beta-\tau)+o(1)},
}
\tag{15}
\]

and the condition for a power saving is

\[
2\beta-1<\tau<1-\beta.
\]

Both intervals in (9) satisfy this with an automatic fixed margin whenever their own boundaries are respected.

---

## 6. Exact scope and what remains open

### Certified by G383

Within the **exact Route149 root FS-double-sum class**:

1. nonprimitive reciprocal phases descend exactly to primitive modulus;
2. all gcd divisors `d=(Nj,q)` are summable without polynomial family loss;
3. the `P,R<=q'` failure at large `d` is harmless by the direct bound (5);
4. factors of `d` coming from fixed `N` are included; no almost-all-`N` argument occurs;
5. the two Route149 exponent windows are unchanged.

### Not certified by G383

G383 does not promote Route149 as a whole. It does not independently close:

- the exact physical Route125 weight/tensor reduction to the Lemma-2.4 class;
- hidden coefficient dependence not already legal in that reduction;
- repeated-prime, squarepart, `u=1`, and other non-root anatomy;
- the all-small prime-factor sector;
- the entire H5 exterior or any complete Goldbach box.

Route148 remains independently certified on its stated primitive component. G383 should be used as a **descent attachment** to the direct Route149 mechanism, not as evidence that every other Route148/149 scope item is solved.

---

## 7. Exact computational guardrail

A dependency-free checker verified:

- the phase identity (1) for 734,964 triples `(q,K,x)` with `q<160`, `K<220`, `(x,q)=1`;
- the exact symbolic exponents for both FS branches;
- that both Route149 windows imply `2h<sigma<1-h` throughout a rational test grid.

This checker is an algebra guardrail only; the asymptotic proof is the argument above plus the cited primary Lemmas 2.3–2.4.

## Classification

- phase descent (1): **proved lemma**;
- divisor-family restoration (4), (14): **proved lemma**;
- bad-descent direct estimate (5): **proved lemma**;
- unchanged Route149 nonprimitive exponent region, conditional only on legitimate membership in the Route149 FS-double-sum class: **proved descent-transfer lemma**;
- full Route149 component theorem: **still candidate / outside G383 scope**;
- Goldbach conjecture: **OPEN**.
