# G351 RESULT — Route139 Baker component is real only in an upper-prime / admissible-descent subwindow

**Status: partial positive component + exact scope refutation. Goldbach remains OPEN.**

The Route139 cube-free `kappa=mu*mu` prime peel is mathematically useful, and its displayed block exponents are algebraically correct. However, the current candidate over-promotes the **best** Baker dyadic prime block `P~Q` to the whole prime window `Q^(1/2)<=P<=Q`. The whole window does **not** inherit the `beta<13/24` range. A second independent restriction comes from Baker's primitive-numerator hypothesis after the Route125 phase is descended.

The correct reusable statement is therefore an **upper-prime, Baker-admissible phase-descent component lemma**, not a whole-prime-window theorem and not a whole Route125 box theorem.

## 1. Exact arithmetic decomposition

Let
\[
\kappa=\mu*\mu.
\]
Since
\[
\kappa(p)=-2,\qquad \kappa(p^2)=1,\qquad \kappa(p^e)=0\quad(e\ge3),
\]
every `m` on kappa support is cube-free and uniquely
\[
\boxed{m=u v^2,\qquad u,v\text{ squarefree},\quad (u,v)=1,}
\]
with
\[
\boxed{\kappa(m)=\kappa(u)=(-2)^{\omega(u)}.}
\]
For squarefree `u>1`,
\[
\boxed{
\kappa(u)=-\frac2{\log u}\sum_{p\mid u}\kappa(u/p)\log p.
}
\tag{351.1}
\]
This is a true prime-only identity after the square part has been extracted.

Now carry the original Route125 gcd split. Put
\[
g=(a,m),\qquad a=g a_0,\qquad m=g m_0,\qquad (a_0,m_0)=1.
\]
Because `a` is squarefree but a prime of `g` may occur squared in cube-free `m`, define the repeated-overlap factor
\[
h=(g,m_0),\qquad g=h g_1,\qquad m_0=h m_1.
\]
Then
\[
m=h^2g_1m_1.
\]
Writing `m_1=u v^2` gives
\[
\boxed{m=g h u v^2,\qquad \kappa(m)=\kappa(g_1)\kappa(u).}
\tag{351.2}
\]
All required coprimalities are exact. Finite checking verified (351.1)--(351.2), including the repeated-prime overlap, on the ranges recorded in `TRACE.md`.

## 2. Route125 Poisson map and normalization

Peel `u=r p` in (351.1). The physical relation is
\[
\boxed{m=g h r p v^2.}
\tag{351.3}
\]
The Route125 nonzero Poisson phase becomes
\[
\boxed{
e_{a_0}(K\bar p),\qquad
K=(N/g)j\overline{h r v^2}\pmod{a_0}.
}
\tag{351.4}
\]
Because `(a_0,m_0)=1`, the peeled prime is coprime to `a_0`.

Write
\[
A=N^\alpha,\quad M=N^\beta,
\]
and one layer as
\[
g=N^\delta,\quad h=N^\eta,\quad v=N^\nu,\quad r=N^\rho,\quad p=N^\tau.
\]
Then
\[
\boxed{\beta=\delta+\eta+2\nu+\rho+\tau,}
\tag{351.5}
\]
and the reduced modulus length is
\[
\boxed{Q=A/g=N^{\alpha-\delta}.}
\tag{351.6}
\]

The already-certified Route125 Poisson prefactor and frequency length are
\[
\frac{gN}{AM},\qquad H\asymp\frac{AM}{gN},
\]
so their powers cancel. Restoring all outer `r,v` families costs
\[
\boxed{RV}
\]
up to logarithms, using `sum_{r~R}|kappa(r)|<<R log R`. The `g|N` and `h|g` families cost only `N^{o(1)}`.

No target averaging is used; `N` stays fixed.

## 3. Primary Baker theorem and primitive phase descent

Primary source independently checked:

Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. **156.4** (2012), Theorem 2, printed p.352.

For
\[
S_q(a;x)=\sum_{x<p\le2x\atop(p,q)=1}e_q(a\bar p),
\]
Theorem 2 states
\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_\varepsilon
\left(Q^{11/10}x^{4/5}+Qx^{11/12}\right)Q^\varepsilon,
\quad Q^{1/2}\le x\le2Q.
}
\tag{351.7}
\]
Section 3, equation (3.1), gives the corresponding shorter multiplicative prime-interval form used for smooth partial summation.

The numerator in (351.4) need not be primitive. Put
\[
\boxed{d_*=(a_0,(N/g)j).}
\]
After exact descent,
\[
a_0=d_*q',
\qquad
e_{a_0}(K\bar p)=e_{q'}((K/d_*)\bar p),
\qquad (K/d_*,q')=1.
\tag{351.8}
\]
Baker must therefore be applied at modulus scale `Q/d_*`, not `Q`. In the nominal prime window `P>=Q^(1/2)`, its upper length condition requires
\[
\boxed{d_*\lesssim Q/P}
\tag{351.9}
\]
up to fixed dyadic constants.

Thus Baker directly certifies only the **Baker-admissible phase-descent subfamily** (351.9). For fixed outer data, `d_*|(N/g)j`, so summing admissible descent factors costs only `N^{o(1)}`, and the smaller modulus only improves the displayed Baker powers.

The complement `d_*\gg Q/P` is not covered by Theorem 2. A trivial L1 treatment gives, after the full outer restoration, at best
\[
\ll N^{o(1)}RVP^2,
\]
which is non-saving near `P~Q` in the H5 exterior. This is a theorem-interface gap, not evidence that the complement is actually large.

## 4. Exact Baker block exponents

On the admissible phase-descent subfamily, (351.7) gives
\[
\boxed{
\mathcal B_{\rm block}
\ll N^{o(1)}RV\left(Q^{11/10}P^{4/5}+QP^{11/12}\right).
}
\tag{351.10}
\]
Hence
\[
E_1
=\frac{11}{10}\alpha+\frac45\beta
-\frac{19}{10}\delta-\frac45\eta-\frac35\nu+\frac15\rho,
\tag{351.11}
\]
\[
E_2
=\alpha+\frac{11}{12}\beta
-\frac{23}{12}\delta-\frac{11}{12}\eta-\frac56\nu+\frac1{12}\rho.
\tag{351.12}
\]
These are exactly the Route139 candidate exponents. **They are correct.**

## 5. Exact scope flaw: best P-block was mistaken for the whole prime window

To audit all peeled primes in Baker's nominal range, write
\[
P=Q^\theta,
\qquad \frac12\le\theta\le1.
\]
Using (351.5),
\[
\boxed{
E_1(\theta)=
\beta+\left(\frac{11}{10}-\frac\theta5\right)\alpha
-\left(\frac{21}{10}-\frac\theta5\right)\delta-\eta-\nu,
}
\tag{351.13}
\]
\[
\boxed{
E_2(\theta)=
\beta+\left(1-\frac\theta{12}\right)\alpha
-\left(2-\frac\theta{12}\right)\delta-\eta-\nu.
}
\tag{351.14}
\]
Both exponents decrease as `theta` increases. Therefore `P~Q` is the **best** block, while the whole window is controlled by its **worst lower edge** `theta=1/2`.

At that lower edge,
\[
E_1=\beta+\alpha-2\delta-\eta-\nu.
\]
The worst power layer is `delta=eta=nu=0`, so
\[
\boxed{E_1=\alpha+\beta.}
\tag{351.15}
\]
The Route125 H5 exterior has `alpha+beta>1`. Thus Baker Theorem 2 gives no power saving on the lower end of the claimed prime window.

Consequently:

\[
\boxed{
Q^{1/2}\lesssim p\lesssim Q
\text{ is NOT uniformly deleted by the Route139 Baker calculation.}
}
\tag{351.16}
\]

This is the first exact flaw in the candidate's scope.

## 6. What the 13/24 threshold really means

For the **top** prime block `theta=1` and the worst primitive squarefree layer `delta=eta=nu=0`,
\[
E_1=\beta+\frac9{10}\alpha,
\qquad
E_2=\beta+\frac{11}{12}\alpha.
\tag{351.17}
\]
At `alpha=1/2`, the second inequality binds and gives
\[
\boxed{\beta<13/24.}
\tag{351.18}
\]
So `13/24` is genuine for the **upper-prime** component, provided:

- one stays a fixed positive margin below the endpoint;
- the peeled prime block is sufficiently close to `P~Q` on the power scale;
- the phase descent satisfies `d_*\lesssim Q/P` so that Baker's primitive-modulus theorem actually applies.

More generally, retaining only prime blocks `P>=Q^{theta_0}` gives at `alpha=1/2`
\[
\boxed{
\beta<\min\left(\frac9{20}+\frac{\theta_0}{10},
\frac12+\frac{\theta_0}{24}\right).
}
\tag{351.19}
\]
The two bounds cross at `theta_0=6/7`. At the old BC wall `beta=10/19`, a Baker extension begins only once the upper-prime exponent exceeds `29/38` with fixed margin. As `beta` approaches `13/24`, the required peeled-prime exponent approaches `1`.

Thus `13/24` is an **upper-edge limiting component threshold**, not a full-window threshold.

## 7. Corrected reusable lemma

### Upper-prime Baker component lemma

Fix a central/macroscopic Route125 nonzero Poisson dyadic layer at a fixed even target `N`. Perform the exact splits
\[
g=(a,m),\quad g=h g_1,\quad m_0=h u v^2,
\]
and the prime-only peel `u=r p`. Let `Q=A/g`, `P=Q^theta`, `1/2<=theta<=1`, and let
\[
d_*=(a_0,(N/g)j).
\]
Restrict to the subcomponent satisfying Baker's descended-modulus range, in particular `d_*\lesssim Q/P`.

Then, after all `g,h,r,v,j` families are restored, the component is bounded by (351.10), equivalently by the exponents (351.13)--(351.14), up to `N^{o(1)}` and fixed logarithmic losses. It is power-saving whenever both exponents are `<1` by fixed margin.

At `A~N^{1/2}`, this gives a genuine extension beyond the BC wall on a sufficiently upper-prime subwindow, and its limiting top-block threshold is `beta<13/24`.

It does **not** control the full `Q^(1/2)<=P<=Q` peel, the large phase-gcd descent complement, or the whole Route125 box.

## 8. Surviving components / scope guardrail

Still open under this Baker attachment:

1. lower peeled-prime blocks near `P=Q^(1/2)`;
2. phase descent `d_*\gg Q/P`;
3. all-small-prime peel `p<Q^(1/2)`;
4. giant-prime peel `p>Q`;
5. `u=1` squarepart-only kappa component;
6. the full H5 exterior after recombination.

Route125 zero mode is already closed by Route135 and is not reopened.

No Cauchy-first positive shortcut is used. Signs are kept until the exact Baker L1 modulus theorem legally permits absolute values. Baker averages moduli, not targets, so the fixed adversarial Goldbach `N` remains fixed throughout.

## 9. Classification

- cube-free decomposition / prime-only identity: **PROVED**;
- repeated-prime gcd overlap handling: **PROVED**;
- Poisson normalization and outer-family power ledger: **CHECKED / consistent with hostile-certified Route125**;
- Baker block exponents (351.11)--(351.12): **CORRECT**;
- claim that the whole `Q^(1/2)<=p<=Q` component reaches `beta<13/24` at `A~sqrt(N)`: **REFUTED**;
- corrected top/upper-prime, Baker-admissible-descent component reaching toward `13/24`: **LITERATURE-DEPENDENT POSITIVE COMPONENT**;
- full Route125 box improvement to `13/24`: **NOT PROVED**;
- Goldbach conjecture: **OPEN**.
