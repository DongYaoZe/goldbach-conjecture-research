# G351 TRACE — independent audit of Route139 kappa prime-peel Baker component

Date: 2026-08-30
Durable child: `goldbach-g351-260830`
Logical session: `s_4c83e1b9e5519fef6e730148`
Status: independent hostile audit. Goldbach remains OPEN.

## T0. Source discipline and blind fence

Read before/during the derivation:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G351.md`, SHA-256 `0489db3bc8106ad88f397513bb88e7a6b64e01d2c4bcaab22ccca4d586c40deb`.
- Route125 and current Routes135--139 as relevant. The Baker Route139 candidate used for the hostile target has SHA-256 `ef25af870ec166fd422188aef7d99d2797c13c594e17c7bb62031d2745aa4785`.
- `outputs/G273/RESULT.md`, SHA-256 `6e47c34a14127c43a3f0d023108880eb133b7a29092229742ca9f9821a011e61`, only for the already-hostile-certified Route125 gcd/Poisson normalization that G351 is required to carry.
- Primary Baker source: Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), cached PDF SHA-256 `2b1b0690e08489b077bb632fef2d6ea777ebe6684dc02efe5d6af9e67127cbda`; cached text SHA-256 `a5a1b4b338a9645dc2b15bd02b1c9b914f7657fa737376d13ba3b0fb5fcbf8f6`.

Hard task fence obeyed: **no `G352`, `G353`, `G354`, `G355`, or `G356` RESULT/TRACE was read**. This child will not unblind them.

The current Route138 file changed concurrently during the session from candidate to a hostile-certified partial-discrepancy wording; the re-read current SHA-256 was `0afd56e22095f2274d68b44d7d546e59d872fb3376be4a3f341b595a2bea5b7c`. This does not affect the Route139 Baker calculation below.

No Lean/lake. No push/reset/clean.

## T1. Exact kappa support and cube-free decomposition

Let
\[
\kappa=\mu*\mu.
\]
For a prime power,
\[
\kappa(p)=-2,\qquad \kappa(p^2)=1,\qquad \kappa(p^e)=0\quad(e\ge3).
\]
Hence every `m` with `kappa(m)!=0` is cube-free and has a unique decomposition
\[
\boxed{m=u v^2,\qquad u,v\text{ squarefree},\quad (u,v)=1,}
\]
and multiplicativity gives
\[
\boxed{\kappa(m)=\kappa(u)=(-2)^{\omega(u)}.}
\]

For squarefree `u>1`, coefficientwise in the formal prime logarithms,
\[
\sum_{p\mid u}\kappa(u/p)\log p
=(-2)^{\omega(u)-1}\log u
=-\frac12\kappa(u)\log u.
\]
Therefore
\[
\boxed{
\kappa(u)=-\frac{2}{\log u}\sum_{p\mid u}\kappa(u/p)\log p.
}
\tag{T1.1}
\]
This is genuinely prime-only after extracting `v^2`; no prime-square term is hidden in the peel.

Finite exact checker: for every `2<=m<10000` on kappa support, the unique `uv^2` decomposition, `kappa(m)=kappa(u)=(-2)^omega(u)`, and the formal-log coefficient identity (T1.1) all passed.

## T2. Original Route125 gcd split and repeated-prime overlap

The lifted smooth box has
\[
-\sum_{ab+mf=N}\mu(a)\kappa(m)\frac{\log b\log f}{\log(mf)}W.
\]
On nonzero terms `a` is squarefree and `m` is cube-free. Put
\[
g=(a,m),\qquad a=g a_0,\qquad m=g m_0,\qquad (a_0,m_0)=1.
\]
A solution forces `g|N`. Because a prime of `g` may occur to exponent two in `m`, one cannot blindly factor `kappa(g)kappa(m_0)`. The exact repeated-overlap split is
\[
h=(g,m_0),\qquad g=h g_1,\qquad m_0=h m_1.
\]
Then `h,g_1,m_1,a_0` are pairwise coprime in the required senses, and
\[
m=h^2g_1m_1.
\]
Decompose
\[
m_1=u v^2,
\]
with squarefree pairwise-coprime `u,v`. Then
\[
\boxed{m=h^2g_1u v^2=g h u v^2,\qquad \kappa(m)=\kappa(g_1)\kappa(u).}
\tag{T2.1}
\]
The square on `h` contributes local kappa value `1`, which is why the overlap is harmless only after it is explicitly extracted.

Finite exact checker: (T2.1), all pairwise coprimalities, and the kappa factorization passed on 63,232 squarefree-a/cube-free-m pairs in the finite test range.

## T3. Prime peel and the exact reciprocal phase

Apply (T1.1) and write
\[
u=r p,
\]
where `p` is the selected prime divisor and `r` is squarefree with `(r,p)=1`. For fixed `g,h,g_1,v,r`, the physical m relation is
\[
\boxed{m=g h r p v^2.}
\tag{T3.1}
\]
Since `(a_0,m_0)=1`, every one of `h,r,p,v` is invertible modulo `a_0`.

The already-certified Route125 Poisson phase is
\[
e_{a_0}\!\left((N/g)j\overline{m_0}\right),
\qquad m_0=h r p v^2,
\]
so for fixed outer data
\[
\boxed{
e_{a_0}\!\left(K\bar p\right),\qquad
K=(N/g)j\,\overline{h r v^2}\pmod{a_0}.
}
\tag{T3.2}
\]
Thus the peeled variable is literally a prime inverse variable.

Signs are retained through this reparametrization: the coefficient is `mu(g a0) kappa(g1) kappa(r)` times the exact `-2 log p/log u` peel factor and the smooth separated amplitudes. No Cauchy-first step is used.

## T4. Route125 Poisson normalization

Let
\[
A=N^\alpha,\quad M=N^\beta,
\]
and in one exact layer write
\[
g=N^\delta,\quad h=N^\eta,\quad v=N^\nu,\quad r=N^\rho,\quad p=N^\tau.
\]
From (T3.1),
\[
\boxed{\beta=\delta+\eta+2\nu+\rho+\tau.}
\tag{T4.1}
\]
The reduced modulus scale is
\[
\boxed{Q=A/g=N^{\alpha-\delta}.}
\tag{T4.2}
\]
For `MF=N` up to the certified polylogarithmic central/macroscopic slack, Poisson in `f` has prefactor
\[
F/a_0\asymp gN/(AM)
\]
and material frequency length
\[
H\asymp a_0/F\asymp AM/(gN).
\]
Hence after summing a dyadic `j` family by Baker's `max_a`,
\[
\boxed{(gN/(AM))\,H\asymp1.}
\tag{T4.3}
\]
All dyadic-sign/frequency/Mellin separations cost only logarithms. If `H<1` by a fixed power, the nonzero Poisson family is already rapidly negligible; the hard layer is therefore the small-g material-frequency sector.

The divisor families `g|N`, `h|g`, and the fixed `g_1=g/h` cost `N^{o(1)}`. The squarepart family has cardinality `O(V)`. For the residual squarefree coefficient,
\[
\sum_{r\sim R}|\kappa(r)|\ll R\log R,
\]
so restoring the complete `r,v` families costs, at the power level,
\[
\boxed{RV.}
\tag{T4.4}
\]
The `log p/log u` factor is only logarithmic on a Baker-scale prime block.

## T5. Primary Baker theorem, exact interface

Primary source directly checked: Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012).

Theorem 2, printed p.352 (PDF p.2), defines
\[
S_q(a;x)=\sum_{x<p\le2x\atop(p,q)=1}e_q(a\bar p)
\]
with `(a,q)=1`, and states
\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_\varepsilon
\bigl(Q^{11/10}x^{4/5}+Qx^{11/12}\bigr)Q^\varepsilon,
\qquad Q^{1/2}\le x\le2Q.
}
\tag{T5.1}
\]
The averaging variable is the modulus `q`; the Goldbach target `N` is not averaged. Uniformity in the primitive phase numerator is exactly the displayed maximum.

Section 3 (printed p.363), equation (3.1), proves the same bound for
\[
S_q(a;x,\xi)=\sum_{x<p\le(1+\xi)x}e_q(a\bar p),\qquad 0<\xi\le1,
\]
which is the theorem-facing short-interval form used for smooth dyadic partial summation. No target averaging enters.

The coefficient/coprimality hypotheses relevant here are therefore:

1. peeled `p` is prime;
2. `(p,q)=1`;
3. the phase numerator must be primitive modulo the modulus to which Theorem 2 is applied;
4. prime length must lie between the square root and twice the modulus scale.

Items 2--4 are the points that must survive the Route125 map.

## T6. Primitive phase descent is not optional

In (T3.2), multiplication by the inverse of `h r v^2` does not change the gcd with `a_0`, so put
\[
\boxed{d_*=(a_0,(N/g)j).}
\]
Write
\[
a_0=d_*q',\qquad (K/d_*,q')=1.
\]
Then exactly
\[
\boxed{e_{a_0}(K\bar p)=e_{q'}((K/d_*)\bar p)}
\tag{T6.1}
\]
for every `(p,a_0)=1`. This phase-descent identity was finitely checked in 73,161 cases.

Because `a_0` is squarefree, for fixed `d_*` the map `a_0=d_*q'` is one-to-one with the extra coprimality restrictions only shrinking Baker's modulus family. Moreover `d_*|(N/g)j`, so the number of possible `d_*` is `N^{o(1)}` for each fixed frequency.

But the modulus has changed from `Q` to `Q/d_*`. Baker now requires
\[
(Q/d_*)^{1/2}\lesssim P\lesssim Q/d_*.
\tag{T6.2}
\]
Since the Route139 prime window begins at `P>=Q^{1/2}`, the lower inequality is automatic, but the upper one forces, up to harmless fixed dyadic constants,
\[
\boxed{d_*\lesssim Q/P.}
\tag{T6.3}
\]
Thus Theorem 2 certifies only the **Baker-admissible phase-descent subfamily** (T6.3). For `P\asymp Q`, this means essentially primitive/bounded phase gcd. A polynomially large `d_*` cannot simply be absorbed into Baker's `max_{(a,q)=1}`.

For admissible `d_*`, Baker at modulus scale `Q/d_*` is no worse than the `d_*=1` power exponent, and summing the divisor family costs only `N^{o(1)}`.

For the complement `d_*>cQ/P`, Theorem 2 does not apply. A direct L1 bound shows why this is not a cosmetic issue. For fixed `j`, grouping by `d_*| (N/g)j` and using at most `O(Q/d_*)` reduced moduli gives
\[
\sum_{d_*>cQ/P}\frac{QP}{d_*}
\ll N^{o(1)}P^2.
\]
After the full `r,v` restoration this is
\[
\boxed{\ll N^{o(1)}RVP^2.}
\tag{T6.4}
\]
Its power exponent is
\[
E_{\rm bad}=\rho+\nu+2\tau
=\beta-\delta-\eta-\nu+\tau.
\tag{T6.5}
\]
Near the top prime block in the primitive `g=h=v=1` layer, `tau=alpha`, so `E_bad=alpha+beta>1` in the H5 exterior. This is not a lower bound; it is an exact certificate that trivial descent bookkeeping does **not** close the missing nonprimitive subfamily.

## T7. Baker block exponent ledger — candidate algebra is correct

Assume first the Baker-admissible phase-descent subfamily. Baker (T5.1), Poisson cancellation (T4.3), and outer restoration (T4.4) give
\[
\boxed{
\mathcal B_{\rm block}
\ll N^{o(1)}RV\left(Q^{11/10}P^{4/5}+QP^{11/12}\right).
}
\tag{T7.1}
\]
The two raw exponents are
\[
E_1=\rho+\nu+\frac{11}{10}(\alpha-\delta)+\frac45\tau,
\]
\[
E_2=\rho+\nu+(\alpha-\delta)+\frac{11}{12}\tau.
\tag{T7.2}
\]
Eliminating `tau` via (T4.1) yields exactly Route139's displayed formulas:
\[
\boxed{
E_1=\frac{11}{10}\alpha+\frac45\beta
-\frac{19}{10}\delta-\frac45\eta-\frac35\nu+\frac15\rho,
}
\tag{T7.3}
\]
\[
\boxed{
E_2=\alpha+\frac{11}{12}\beta
-\frac{23}{12}\delta-\frac{11}{12}\eta-\frac56\nu+\frac1{12}\rho.
}
\tag{T7.4}
\]
So there is **no algebraic error** in these two exponents. Gcd-overlap and squarepart powers do improve a fixed `(rho,tau)` block.

## T8. Exact flaw: the whole prime window is controlled by the worst P-block, not the best

To audit the full Baker window, parameterize the peeled prime by
\[
\boxed{P=Q^\theta,\qquad \frac12\le\theta\le1}
\]
at the power level. Then
\[
\tau=\theta(\alpha-\delta),
\qquad
\rho=\beta-\delta-\eta-2\nu-\theta(\alpha-\delta).
\]
Substituting into (T7.2) gives the sharper exact formulas
\[
\boxed{
E_1(\theta)=
\beta+\left(\frac{11}{10}-\frac\theta5\right)\alpha
-\left(\frac{21}{10}-\frac\theta5\right)\delta
-\eta-\nu,
}
\tag{T8.1}
\]
\[
\boxed{
E_2(\theta)=
\beta+\left(1-\frac\theta{12}\right)\alpha
-\left(2-\frac\theta{12}\right)\delta
-\eta-\nu.
}
\tag{T8.2}
\]
For every genuine reduced-modulus layer `alpha>delta`, **both decrease as theta increases**. Hence:

- `P\asymp Q` (`theta=1`) is the **best** Baker block;
- the full component `Q^{1/2}\lesssim P\lesssim Q` is governed by the **worst** lower-edge block `theta=1/2`.

At `theta=1/2`,
\[
E_1=\beta+\alpha-2\delta-\eta-\nu,
\]
\[
E_2=\beta+\frac{23}{24}\alpha-\frac{47}{24}\delta-\eta-\nu.
\tag{T8.3}
\]
The worst power layer is indeed `delta=eta=nu=0`, giving
\[
\boxed{E_1=\alpha+\beta.}
\tag{T8.4}
\]
Therefore in the H5 exterior `alpha+beta>1` the lower end of the claimed Baker prime window has **no power saving at all** from Theorem 2.

This is the first exact flaw in the Route139 scope. The sentence that the exponents increase with `rho` and therefore the *best* block has `P~Q` is correct; the subsequent promotion of that best-block exponent to the entire `Q^{1/2}<=P<=Q` component is not.

## T9. What the 13/24 exponent actually certifies

For `theta=1`, (T8.1)--(T8.2) in the primitive `delta=eta=nu=0` layer become
\[
E_1=\beta+\frac9{10}\alpha,
\qquad
E_2=\beta+\frac{11}{12}\alpha.
\tag{T9.1}
\]
At `alpha=1/2`, these require
\[
\beta<\frac{11}{20},
\qquad
\beta<\frac{13}{24},
\]
so the second is binding:
\[
\boxed{\beta<13/24.}
\tag{T9.2}
\]
Thus the `13/24` arithmetic is genuine **for the top prime block**, subject also to the Baker-admissible descent condition (T6.3) and a fixed positive margin. It is not a theorem for the whole prime window.

More generally, if one keeps only prime blocks `P>=Q^{\theta_0}` with fixed `1/2<theta_0<=1`, the primitive-layer sufficient conditions at `alpha=1/2` are
\[
\boxed{
\beta<\min\left(\frac9{20}+\frac{\theta_0}{10},
\frac12+\frac{\theta_0}{24}\right).
}
\tag{T9.3}
\]
The two bounds cross at
\[
\theta_0=6/7.
\]
At the old Bettin--Chandee wall `beta=10/19`, the first Baker inequality requires
\[
\theta_0>29/38,
\]
while the second only requires `theta_0>12/19`. Hence a genuinely new **upper-prime** component already appears once the peeled prime exponent is above `29/38` (with fixed margin), but the lower Baker half remains uncovered.

As `beta` approaches `13/24`, the required `theta_0` approaches `1`. So `13/24` is an upper-edge limiting threshold, not a uniform full-window threshold.

## T10. Scope and surviving complements

The strongest G351 statement is therefore component-level only.

Baker 2012 certifies, with fixed margins, those Route139 peeled-prime dyadic blocks for which:

1. `u>1` and one prime divisor `p` is peeled by (T1.1);
2. `P=Q^theta` lies in the Baker range and satisfies the desired upper-prime threshold;
3. after phase descent `d_*=(a_0,(N/g)j)`, the reduced modulus still satisfies Baker's upper-length condition, equivalently `d_*\lesssim Q/P` up to fixed dyadic constants;
4. all `g,h,v,r,j` families are restored as in T4.

The following are **not** deleted by this lemma:

- the lower part of the nominal Baker window near `P=Q^{1/2}`;
- the large phase-gcd descent family `d_*\gg Q/P`;
- peeled primes below `Q^{1/2}`;
- peeled primes above `Q`;
- the `u=1` squarepart-only kappa component;
- any remaining prime-peel complements or the whole Route125 H5 box.

Route125 zero mode is already closed by Route135 and is not reopened here. This audit is only about the nonzero H5 arithmetic component.

## T11. Fixed-N and sign audit

The Goldbach target `N` is fixed throughout. Baker averages moduli, not targets. The fixed target enters only in the phase numerator `(N/g)j`; Theorem 2's numerator maximum handles it **after** primitive descent. No averaged-N substitution occurs.

No Cauchy-first positive shortcut is used. The Möbius/kappa signs are retained until the exact Baker L1 modulus theorem is invoked for the isolated admissible component. Absolute values over outer `r,v,g,h` families are then legal and are explicitly costed in T4/T7.

No Poisson zero mode is omitted; it belongs to the already-closed Route135 complete-box zero analysis, not this nonzero component.

## T12. Classification

- cube-free `uv^2` decomposition and prime-only kappa identity: **PROVED LEMMA**;
- repeated-prime overlap split `g=h g1`, `m0=h m1`, kappa factorization: **PROVED LEMMA**;
- Route125 Poisson normalization and frequency cancellation: **imported hostile-certified project input, independently rechecked algebraically here**;
- Baker 2012 Theorem 2 mapping for primitive/Baker-admissible phase descent: **LITERATURE-DEPENDENT POSITIVE COMPONENT**;
- Route139 raw exponents (T7.3)--(T7.4): **CORRECT**;
- Route139 promotion of `P~Q` exponents to the entire `Q^(1/2)<=P<=Q` prime-window component: **REFUTED / SCOPE ERROR** by (T8.1)--(T8.4);
- `beta<13/24` at `alpha=1/2`: **VALID ONLY FOR THE TOP-PRIME, BAKER-ADMISSIBLE-DESCENT SUBCOMPONENT WITH FIXED MARGIN**, not the whole window and not the whole box;
- nonprimitive large phase-gcd complement: **OPEN** under Baker Theorem 2 alone;
- full H5 exterior: **OPEN**;
- Goldbach conjecture: **OPEN**.

## T13. Finalization evidence

- Independent verdict completed without reading any G352--G356 RESULT/TRACE.
- RESULT.md frozen SHA-256: $hash.
- RESULT.md set read-only after hashing; no further RESULT edits are permitted in this session.
- Pre-write baseline: outputs/G351 was absent.
- Final scope check: recursive file count is exactly two (RESULT.md, TRACE.md), and scope-restricted Git status reports only outputs/G351/.
- Primary Baker PDF SHA-256: 2b1b0690e08489b077bb632fef2d6ea777ebe6684dc02efe5d6af9e67127cbda.
- Route139 target SHA-256 audited: ef25af870ec166fd422188aef7d99d2797c13c594e17c7bb62031d2745aa4785.
- No Lean/lake and no push were run.
