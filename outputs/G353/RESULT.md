# G353 RESULT — Route139 algebra/gcd audit through repeated-prime layers

Status: **PARTIAL CERTIFICATION + IMPORTANT CORRECTION. Goldbach remains OPEN.**

## Executive verdict

The exact arithmetic core of Route139 is correct:

1. for squarefree `a` and cube-free `m` on `kappa=mu*mu` support, the decomposition
   \[
   g=(a,m)=h g_1,\qquad m=h^2g_1uv^2
   \]
   is unique with the required pairwise coprimalities;
2. \(\kappa(m)=\kappa(g_1)\kappa(u)\);
3. for squarefree `u>1`, the prime-only peel
   \[
   \kappa(u)=-\frac{2}{\log u}\sum_{p\mid u}\kappa(u/p)\log p
   \]
   is exact;
4. `u=1` must be split separately and is harmless by a direct dimension bound in the square-root H5 collar;
5. nonprimitive phase numerators descend exactly to a primitive smaller modulus.

However, the Route139 Baker conclusion must be narrowed. The displayed exponents were evaluated at the **best** residual block `p~Q`. The prime peel also contains Baker-eligible blocks down to `p~Q^(1/2)`, and after restoring the `r` family the bound worsens monotonically as `p` decreases. In the primitive squarefree layer the bottom Baker endpoint has

\[
\boxed{E_{B,1}=\alpha+\beta,}
\]

so it gives no power saving in the active Route125 regime `alpha+beta>=1`.

Thus the `beta<13/24` endpoint at `alpha=1/2` certifies only a **top-prime subwindow**, not the entire Baker prime window.

## 1. Exact decomposition and coprimalities

Let `a` be squarefree and `kappa(m)!=0`. Then `m` is cube-free. Put

\[
g=(a,m),\qquad a=ga_0.
\]

For each `p|g`, because `a` is squarefree, `v_p(m)` is either 1 or 2. Put `p` into `g1` in the first case and into `h` in the second. Then uniquely

\[
g=h g_1,\qquad (h,g_1)=1.
\]

For primes of `m` outside `g`, put exponent-1 primes into `u` and exponent-2 primes into `v`. Then uniquely

\[
\boxed{m=h^2g_1uv^2},
\]

with `h,g1,u,v` squarefree and

\[
\boxed{h,g_1,u,v,a_0\text{ pairwise coprime}.}
\]

Since

\[
\kappa(p)=-2,\qquad \kappa(p^2)=1,
\]

multiplicativity gives

\[
\boxed{\kappa(m)=\kappa(g_1)\kappa(u).}
\]

Also the original fixed-target equation `ab+mf=N` implies

\[
\boxed{g\mid N}.
\]

Therefore the `g` family is divisor-many, not a free polynomial-length family.

## 2. Prime peel and the `u=1` layer

For squarefree `u>1`, every `p|u` satisfies

\[
\kappa(u/p)=-\frac12\kappa(u),
\]

and `sum_{p|u} log p=log u`, proving the prime-only identity exactly.

For `u=1`, the logarithmic identity is undefined and may not be used. Here

\[
m=h^2g_1v^2=g h v^2.
\]

After the Route125 Poisson prefactor and nonzero frequency length cancel, direct counting costs

\[
\frac Ag\left(\frac{M}{gh}\right)^{1/2},
\]

so with `g=N^delta`, `h=N^eta`,

\[
\boxed{E_{u=1}=\alpha+\frac\beta2-\frac32\delta-\frac12\eta.}
\]

At `alpha=1/2`, this is `<1` for every `beta<1`; hence `u=1` is not the H5 obstruction near `beta≈0.53`.

## 3. Exact nonprimitive phase descent

After `u=rp`, the phase is

\[
e_{a_0}\!\left((N/g)j\,\overline{hrpv^2}\right).
\]

Set

\[
K_0=(N/g)j,\qquad d=(K_0,a_0),\qquad a_0=dq.
\]

Since `hrv^2` is invertible modulo `a0`, multiplying `K0` by its inverse does not alter the gcd with `a0`. The phase descends exactly to

\[
\boxed{e_q(a'\bar p)},
\]

where

\[
a'\equiv (K_0/d)\overline{hrv^2}\pmod q,
\qquad (a',q)=1.
\]

Thus the Baker modulus is the **descended** modulus

\[
\boxed{q=a_0/d},
\]

not automatically `a0`.

For fixed `g,j`, `d|(N/g)j`, so the number of `d` is `N^{o(1)}`. If `q=1`, then the phase is constant, but only divisor-many `a0` occur; the resulting peeled block is trivially `N^{beta-delta-eta-nu+o(1)}` and is harmless in the relevant `beta<1` collar.

## 4. Full family ledger

Write

\[
g=N^\delta,\quad h=N^\eta,\quad v=N^\nu,
\quad r=N^\rho,\quad p=N^\tau,\quad d=N^\sigma.
\]

Because `g=hg1`, the `g1` exponent is `delta-eta` and `0<=eta<=delta`. The physical relation is

\[
\boxed{\beta=\delta+\eta+2\nu+\rho+\tau.}
\]

The descended modulus exponent is

\[
\boxed{\lambda=\alpha-\delta-\sigma.}
\]

Family costs:

- `g|N`: `N^{o(1)}`;
- `h,g1`: jointly `N^{o(1)}`; indeed
  \[
  \sum_{hg_1\mid N,(h,g_1)=1}|\kappa(g_1)|\le 4^{\omega(N)}=N^{o(1)};
  \]
- `v`: cost `N^nu`;
- `r`: using `|kappa(r)|<=tau(r)`, cost `N^{rho+o(1)}`;
- `d`: divisor-many for fixed `g,j`, but its size changes `q`;
- Poisson frequency `j`: its length `AM/(gN)` cancels the prefactor `gN/(AM)` after the prime theorem is applied for each fixed `j`.

No fixed-target averaging is introduced.

## 5. Baker 2012 theorem interface

Primary source: Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012).

Printed p.351 defines

\[
S_q(a;x)=\sum_{x<p\le2x\atop(p,q)=1}e_q(a\bar p).
\]

Theorem 2, printed p.352, states

\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll (Q^{11/10}x^{4/5}+Qx^{11/12})Q^\varepsilon
}
\]

for

\[
\boxed{Q^{1/2}\le x\le2Q.}
\]

The averaging variable is `q`; the theorem has no target variable. Its maximum over primitive numerators exactly permits the fixed `N`-dependent descended numerator above.

Section 3, printed pp.362–363, works with `S_q(a;x,beta)` for fixed `beta in (0,1]` and proves the same average form (3.1). The literal published theorem is unweighted; a general smooth `W(p/P)` version should be recorded as a derived proof-form lemma rather than silently identified with Theorem 2. This caveat is secondary to the exponent failure below.

## 6. Correct descended Baker exponents

For a fixed dyadic block, after restoring `v,r` and writing `q=N^lambda`, Baker gives

\[
\boxed{
E_1=\frac{11}{10}\alpha+\beta
-\frac{21}{10}\delta-\eta-\nu
-\frac{11}{10}\sigma-\frac15\tau,
}
\]

\[
\boxed{
E_2=\alpha+\beta-2\delta-\eta-\nu-\sigma-\frac1{12}\tau.
}
\]

For `sigma=0`, eliminating `tau` in favor of `rho` reproduces Route139's displayed fixed-block formulas. Those formulas are therefore algebraically correct.

The theorem window is

\[
\boxed{\lambda/2\le\tau\le\lambda.}
\]

Both exponents decrease as `tau` increases. Hence `p~q` is the best block and `p~q^(1/2)` is the worst.

At `tau=lambda`:

\[
E_{1,top}=\frac9{10}\alpha+\beta
-\frac{19}{10}\delta-\eta-\nu-\frac9{10}\sigma,
\]

\[
E_{2,top}=\frac{11}{12}\alpha+\beta
-\frac{23}{12}\delta-\eta-\nu-\frac{11}{12}\sigma.
\]

At `tau=lambda/2`:

\[
\boxed{E_{1,bot}=\alpha+\beta-2\delta-\eta-\nu-\sigma,}
\]

\[
E_{2,bot}=\frac{23}{24}\alpha+\beta
-\frac{47}{24}\delta-\eta-\nu-\frac{23}{24}\sigma.
\]

Since `E1_bot-E2_bot=lambda/24>=0`, the first term binds at the lower endpoint.

All coefficients of `delta,eta,nu,sigma` are favorable. Therefore the worst structural layer is indeed

\[
\boxed{\delta=\eta=\nu=\sigma=0,}
\]

i.e. `g=h=g1=v=d=1`: squarefree `m=u` and primitive phase numerator. So **primitive squarefree `m` is genuinely worst with respect to the gcd/repeated-prime/descent layers.**

But within that structural layer the worst restored `r` family occurs at `p~Q^(1/2)`, where

\[
\boxed{E_{1,bot}=\alpha+\beta.}
\]

Hence there is no Baker power saving for the entire theorem window in the nonzero Route125 region `alpha+beta>=1`.

## 7. What the `13/24` endpoint actually proves

In the primitive layer,

\[
E_1=\frac{11}{10}\alpha+\beta-\frac15\tau,
\qquad
E_2=\alpha+\beta-\frac1{12}\tau.
\]

Power saving requires

\[
\tau>\frac{11}{2}\alpha+5\beta-5,
\qquad
\tau>12(\alpha+\beta-1),
\]

plus `alpha/2<=tau<=alpha`, all with fixed margin.

Thus only the upper-prime subwindow

\[
\boxed{
\max\!\left(\frac\alpha2,\frac{11}{2}\alpha+5\beta-5,
12(\alpha+\beta-1)\right)+\varepsilon<\tau\le\alpha-\varepsilon
}
\]

is certified by this ledger.

At `alpha=1/2`:

- `beta=10/19`: threshold `tau>29/76`; the bottom Baker endpoint has `E1=39/38>1`;
- `beta=53/100`: threshold `tau>2/5`; bottom `E1=103/100`, while the top block has exponents `49/50` and `593/600`;
- `beta=13/24`: the second threshold reaches `tau>1/2`, so the strict upper-prime window disappears; the top second exponent is exactly `1`.

Therefore

\[
\boxed{\beta<13/24\text{ at }\alpha=1/2}
\]

is correctly the endpoint for the **existence of a top-prime saving subwindow**, but it is **not** a deletion theorem for every peeled prime with `Q^(1/2)<=P<=Q`.

For nonprimitive phases the theorem window must be written relative to `q=a0/d`, not `a0`.

## 8. Finite exact checks

`outputs/G353/exact_audit.py` passed:

- 45,453 squarefree-`a`/cube-free-`m` decomposition checks;
- 2,710 explicit `u=1` cases;
- 67,710 exact prime-peel coefficient checks;
- 2,249,590 exact nonprimitive phase descents for fixed even targets `N in {60,84,120,180,420}`;
- 153,764 `q=1` degenerate phase checks;
- exact rational endpoint checks, including `39/38` at `(alpha,beta,tau)=(1/2,10/19,1/4)` and `E2=1` at the top of `(1/2,13/24)`.

All finite checks passed.

## Final classification

- decomposition/coprimality: **proved_lemma**;
- `kappa` factorization: **proved_lemma**;
- squarefree prime peel: **proved_lemma**;
- `u=1` H5-collar bound: **proved_lemma**;
- nonprimitive phase descent and divisor-family count: **proved_lemma**;
- primitive squarefree layer is worst among `g,h,g1,v,d` layers: **proved_lemma**;
- Route139 whole Baker-window interpretation of (139.2): **refuted / must be narrowed**;
- corrected upper-prime subwindow and `13/24` endpoint: **proved from Baker Theorem 2 plus the stated dyadic ledger**, subject to the separate smooth-weight interface caveat.

This does not close H5 and does not prove Goldbach.

**Goldbach remains OPEN.**
