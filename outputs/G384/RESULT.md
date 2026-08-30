# G384 RESULT — squareparts do not kill the direct FS residual bound; they shorten the hard core

## Verdict

**Positive squarepart extension for the Route149 direct Fouvry--Shparlinski component, plus an exact repair of how Route148 scales with the restored `v` family. Goldbach remains OPEN.**

Write the cube-free part of the Route125 logarithmic lift as
\[
m=u v^2,
\qquad u,v\text{ squarefree},\qquad (u,v)=1,
\]
so that
\[
\kappa(m)=(\mu*\mu)(m)=\kappa(u)=(-2)^{\omega(u)}.
\]
On the prime-peel component put `u=rp`, with `p` prime and `r` squarefree. At the primitive Route149 root
\[
Q=A=N^{1/2},\qquad V=N^\nu,\quad P=N^\tau,\quad R=N^\rho,
\]
the physical relation is
\[
\boxed{\rho=\beta-2\nu-\tau.}
\tag{384.1}
\]

For fixed `v`, Fouvry--Shparlinski Lemma 2.4 sees exactly the same two variables `(p,r)` as Route149. Restoring all `v\asymp V` costs `V=N^\nu`, but the residual length has simultaneously shortened by `V^2`. The four family-restored powers are
\[
\boxed{E_1=\frac58+\frac34\beta-\frac12\nu-\frac14\tau,}
\tag{384.2}
\]
\[
\boxed{E_2=\frac12+\frac34\beta-\frac12\nu+\frac14\tau,}
\tag{384.3}
\]
\[
\boxed{E_3=\frac58+\frac12\beta+\frac14\tau,}
\tag{384.4}
\]
\[
\boxed{E_4=\frac12+\beta-\nu-\frac14\tau.}
\tag{384.5}
\]
Thus the squarepart count never creates a positive power loss relative to the squarefree direct-FS ledger: `E1,E2` improve by `nu/2`, `E3` is exactly neutral, and `E4` improves by `nu`.

The exact direct-FS windows, including the literal theorem-length conditions `P,R<=Q`, are
\[
\boxed{
\max\!\left(0,\beta-2\nu-\frac12,3\beta-2\nu-\frac32\right)
<\tau<
\min\!\left(\frac12,\beta-2\nu,2-3\beta+2\nu\right)
}
\tag{384.6}
\]
or
\[
\boxed{
\max\!\left(0,\beta-2\nu-\frac12,4\beta-4\nu-2\right)
<\tau<
\min\!\left(\frac12,\beta-2\nu,\frac32-2\beta\right).
}
\tag{384.7}
\]
Every inequality is to be used with fixed positive margin.

Projecting over the peeled-prime scale gives a clean largest root-level region for this direct Lemma-2.4 argument:
\[
\boxed{
\frac12<\beta<\frac34,\qquad
0\le\nu<\frac\beta2,\qquad
\nu>\frac32\beta-\frac78.
}
\tag{384.8}
\]
For `beta<7/12`, `nu=0` is allowed and this recovers Route149. For `7/12<=beta<3/4`, a sufficiently large squarepart actually creates a new direct-FS region by shortening `rp` faster than the `v` family grows.

For `beta>=3/4`, the direct FS windows are empty after the physical `rp` factorization constraints are imposed. However, the tagged peeled component is trivially sparse when
\[
\boxed{\nu>\beta-\frac12,}
\tag{384.9}
\]
because its complete `(q,v,r,p)` family has size
\[
N^{1/2+\nu+(\beta-2\nu)+o(1)}
=N^{1/2+\beta-\nu+o(1)}=o(N/\log N).
\]
Consequently, for `3/4<=beta<1`, the large-squarepart collar `beta-1/2<nu<beta/2` is already easy without Lemma 2.4.

The endpoint `u=1` is separate and easier: then `m=v^2`, `kappa(m)=1`, there is no peeled prime or signed residual variable, and direct counting gives
\[
\boxed{
\text{squarepart-only layer}\ll N^{1/2+\beta/2+o(1)}
}
\tag{384.10}
\]
for `beta<1`. Thus `u=1` is power-saving throughout the non-endpoint Route125 range and should not be forced into the FS prime-peel theorem.

## 1. Exact cube-free and gcd anatomy

If `kappa(m)\neq0`, every prime exponent of `m` is `0,1,2`; hence uniquely
\[
m=u v^2,
\quad u,v\text{ squarefree},\quad(u,v)=1,
\]
and since
\[
\kappa(p)=-2,\qquad \kappa(p^2)=1,
\]
one has `kappa(m)=kappa(u)`.

In the Route125 gcd split let
\[
g=(a,m),\quad a=ga_0,\quad m=gm_0,
\]
and decompose, as in Route139,
\[
g=h g_1,\qquad m_0=h m_1,
\qquad m=h^2g_1m_1.
\]
Writing `m1=u v^2=rpv^2` gives
\[
\boxed{m=h^2g_1rpv^2,\qquad m_0=hrpv^2.}
\tag{384.11}
\]
All of `h,r,p,v` are units modulo `a0` because `(m0,a0)=1`. The nonzero Poisson phase is therefore
\[
e_{a_0}\!\left((N/g)j\,\overline{h r p v^2}\right)
=e_{a_0}\!\left(a_{h,v}\,\overline{rp}\right),
\tag{384.12}
\]
where
\[
a_{h,v}\equiv (N/g)j\,\overline{h v^2}\pmod{a_0}.
\]
Because `h v^2` is a unit modulo `a0`,
\[
\boxed{(a_{h,v},a_0)=((N/g)j,a_0).}
\tag{384.13}
\]
So adding a squarepart does **not** create or remove nonprimitivity. The primitive modulus remains exactly `q=a0`; nonprimitive descent is the separate Route151 issue.

The coefficient also behaves cleanly:
\[
\kappa(m)=\kappa(g_1)\kappa(rp).
\]
On the squarefree prime peel the exact identity
\[
\kappa(u)=-\frac{2}{\log u}\sum_{p\mid u}\kappa(u/p)\log p
\]
leaves the residual coefficient `kappa(r)`; `h^2` and `v^2` contribute coefficient `1`. For every fixed epsilon,
\[
|\kappa(r)|=2^{\omega(r)}\ll_\varepsilon r^\varepsilon.
\]
Thus the FS inner coefficient norm remains `N^o(1)` uniformly in `v`. The prime-peel multiplicity and logarithmic weights cost only `N^o(1)`.

## 2. Primary Fouvry--Shparlinski interface

Primary source independently inspected from the cached text of:

E. Fouvry and I. E. Shparlinski, **“On a ternary quadratic form over primes,” Acta Arith. 150.3 (2011), 285--314**.

The exact results used are:

- **Lemma 2.3, printed p.294:** for every epsilon>0,
  \[
  \sum_{q\asymp Q}J_K(q)\ll (K^2Q+K^4)K^\varepsilon.
  \]
- **Lemma 2.4, printed p.295, equation (2.3):** for `(a,q)=1`, `L,M<=q`, arbitrary cutoffs `1<=M_l<=M`, and an arbitrary finite complex inner coefficient sequence `beta_m`,
  \[
  S(a,q,\beta,L,M,(M_l))
  \ll \|\beta\|_\infty q^\varepsilon
  \min\{q^{1/8}L^{1/2}M^{1/2}J_L^{1/8}J_M^{1/8},
  q^{1/4}L^{3/4}J_M^{1/4},
  q^{1/4}M^{3/4}J_L^{1/4}\}.
  \]
  The outer variable is summed after an absolute value on the inner reciprocal sum; hence restricting that outer variable to the peeled primes is legal.
- **Corollary 2.6, printed pp.295--296:** using the third branch plus Lemma 2.3/Hölder,
  \[
  \sum_{q\asymp Q}\max_{(a,q)=1}S
  \ll \|\beta\|_\infty Q^\varepsilon
  (Q^{5/4}L^{1/2}M^{3/4}+QLM^{3/4}).
  \]
  Applying the same Hölder step to the second Lemma-2.4 branch gives
  \[
  Q^{5/4}L^{3/4}M^{1/2}+QL^{3/4}M.
  \]

No target `N` is averaged. For each fixed adversarial `N`, the primitive numerator produced by (384.12) is absorbed by the source's `max_(a,q)=1`.

## 3. Direct FS squarepart ledger

At the primitive root set
\[
L=P=N^\tau,\qquad M_{FS}=R=N^\rho,
\qquad \rho=\beta-2\nu-\tau.
\]
For fixed `v`, the two averaged FS branches are
\[
Q^{5/4}P^{1/2}R^{3/4}+QPR^{3/4},
\]
and
\[
Q^{5/4}P^{3/4}R^{1/2}+QP^{3/4}R.
\]
Restoring all `v\asymp V` multiplies these by at most `V N^{o(1)}`. Since `Q=N^{1/2}`, substitution of (384.1) gives exactly (384.2)--(384.5).

The first FS branch is power-saving iff
\[
3\beta-2\nu-\frac32<\tau<2-3\beta+2\nu,
\tag{384.14}
\]
and the second iff
\[
4\beta-4\nu-2<\tau<\frac32-2\beta.
\tag{384.15}
\]
The primary theorem additionally requires
\[
0<\tau\le\frac12,
\qquad
0\le\rho=\beta-2\nu-\tau\le\frac12.
\tag{384.16}
\]
Intersecting (384.14)/(384.15) with (384.16) yields (384.6)/(384.7).

### Projection over tau

The first branch already gives the sharp existence projection. Its theorem interval has positive width iff
\[
3\beta-2\nu-\frac32<2-3\beta+2\nu
\iff
\nu>\frac32\beta-\frac78.
\tag{384.17}
\]
Its lower endpoint can lie below the physical upper endpoint `tau<=beta-2nu` iff
\[
3\beta-2\nu-\frac32<\beta-2\nu
\iff
\beta<\frac34.
\tag{384.18}
\]
Under `beta>1/2`, `nu<beta/2`, (384.17), and (384.18), the remaining physical intersections in (384.16) are automatic with fixed margin. Conversely, failure of either (384.17) or (384.18) leaves no interval in either FS branch. This proves the projected region (384.8).

The important strategic conclusion is the opposite of the naive fear: **the `v` family does not kill Route149.** The shortening `R P=M/V^2` compensates for the `V` family and can enlarge the theorem region.

## 4. What happens to certified Route148/Vaughan

Route148 is more delicate because its theorem was certified only with an explicit fixed power gap. For fixed `v`, define the effective residual-product exponent in `Q`-units by
\[
RP=Q^{1+h_v},\qquad
h_v=2\beta-4\nu-1,
\qquad \sigma=2\tau.
\tag{384.19}
\]
G378's certified gap list is the minimum of
\[
\frac{1-6h_v-2c}{8},\quad
\frac{\sigma-4h_v-c}{4},\quad
\frac{1-3h_v-\sigma}{4},\quad
\frac18-h_v,
\]
\[
\frac{c-3h_v}{4},\quad
\sigma-h_v-c.
\tag{384.20}
\]
Restoring `V=N^nu=Q^{2nu}` requires **each** per-`v` gap used by the proof to exceed `2nu`. Thus there must exist `c` with
\[
3h_v+8\nu<c<\min\!\left(
\frac{1-6h_v-16\nu}{2},
\sigma-4h_v-8\nu,
\sigma-h_v-2\nu
\right),
\]
and also
\[
\sigma<1-3h_v-8\nu.
\]
For `h_v>0` these conditions simplify to
\[
\boxed{
0<h_v<\frac1{12}-\frac83\nu,
\qquad
7h_v+16\nu<\sigma<1-3h_v-8\nu.
}
\tag{384.21}
\]
Equivalently,
\[
\boxed{
\frac12+2\nu<\beta<\frac{13}{24}+\frac23\nu,
}
\tag{384.22}
\]
\[
\boxed{
7\beta-6\nu-\frac72<\tau<2-3\beta+2\nu.
}
\tag{384.23}
\]
The beta interval in (384.22) is nonempty only for
\[
\boxed{\nu<\frac1{32}.}
\tag{384.24}
\]
The proper-prime-power and `p|r` error bounds from G378 remain weaker than (384.21) after the same `Q^{2nu}` restoration.

So one must **not** obtain a Route148 squarepart theorem merely by replacing `beta` with `beta-2nu` in its old collar. The full `v` count consumes part of its certified gap. Direct Route149 is substantially more robust because its four powers can be recomputed exactly before taking the `v` sum.

## 5. Trivial large-squarepart collar and u=1

The prime-peel identity has at most `N^o(1)` tagged `(r,p)` representations per `u`. Ignoring all oscillation, the primitive-root family count is
\[
\#\{q\}\#\{v\}\#\{rp\}
\ll N^{1/2+\nu+\beta-2\nu+o(1)}
=N^{1/2+\beta-\nu+o(1)}.
\]
Hence (384.9) is rigorous and does not use primitivity.

If `u=1`, then `m=v^2`, `kappa(m)=1`, and the family count is only
\[
N^{1/2+\beta/2+o(1)}.
\]
There is no prime variable and no residual Möbius sign. Lemma 2.4 should not be invoked on the diagonal phase `e_q(a\overline{v^2})`; the layer is already smaller than the target for every fixed `beta<1`.

## 6. General fixed gcd-layer formula

For reference, let
\[
A=N^\alpha,\quad g=N^\delta,\quad h=N^\eta,
\]
so `q=a0` has exponent `alpha-delta` and
\[
RP=N^{\beta-\delta-\eta-2\nu}.
\]
After restoring the `v` family, the four direct FS powers are
\[
E_1=\frac54\alpha+\frac34\beta-2\delta-\frac34\eta-\frac12\nu-\frac14\tau,
\]
\[
E_2=\alpha+\frac34\beta-\frac74\delta-\frac34\eta-\frac12\nu+\frac14\tau,
\]
\[
E_3=\frac54\alpha+\frac12\beta-\frac74\delta-\frac12\eta+\frac14\tau,
\]
\[
E_4=\alpha+\beta-2\delta-\eta-\nu-\frac14\tau.
\tag{384.25}
\]
The theorem lengths are
\[
\tau\le\alpha-\delta,
\qquad
\beta-\delta-\eta-2\nu-\tau\le\alpha-\delta.
\]
Positive `delta,eta` do not create a new power loss in (384.25); the primitive `delta=eta=0` root is the worst squarepart power ledger for the direct component. Nonprimitive numerator descent remains a separate modulus-length issue and is not claimed here.

## 7. Reusable statement

### Lemma G384-A — primitive direct-FS squarepart prime-peel component

Fix an adversarial even `N`. Consider one smooth/Mellin-separated Route125 nonzero-frequency cell at `A=N^(1/2)` on the primitive numerator and reduced gcd layer, and restrict the cube-free `kappa` coefficient to
\[
m=rpv^2,
\]
with `r,p,v` pairwise coprime, `r,v` squarefree, `p` prime, and dyadic scales
\[
V=N^\nu,\quad P=N^\tau,\quad R=N^{\beta-2\nu-\tau}.
\]
Assume `P,R<=N^(1/2)` and fixed positive distance from all relevant endpoints. If either (384.6) or (384.7) holds, then the complete tagged `(q,v,r,p)` material nonzero-frequency component is
\[
\ll N^{1-\delta_0+o(1)}
\]
for some `delta_0>0`, hence `o(N/log N)`. The complete material frequency family is restored by the same Route125 Poisson prefactor/frequency cancellation; the complete `q` family is already inside the FS modulus average; the `v` family is restored explicitly in (384.2)--(384.5).

This lemma is a component theorem. It does not identify a canonical peeled prime in the all-small anatomy, does not remove the untagged complement, and does not address nonprimitive descent.

## 8. Exact checker

`outputs/G384/checker.py` verifies:

1. the unique `u v^2` decomposition and `kappa(m)=kappa(u)` on a finite cube-free range;
2. primitivity invariance under multiplying the phase numerator by `overline(v^2)`;
3. all four squarepart exponent formulas;
4. the exact projected region (384.8) against a rational grid using the unsimplified interval test;
5. the Route148 `Q^(2nu)` gap-restoration algebra;
6. the `u=1` and large-squarepart trivial exponents.

## Goldbach

**OPEN.** G384 enlarges and clarifies one squarepart-tagged reciprocal component. It does not delete the complete Route125 exterior, the all-small canonical anatomy, nonprimitive/nonreduced layers, or prove Goldbach.
