# G381 TRACE — hostile source/weight audit of Route149 direct FS Lemma-2.4 attachment

Date: 2026-08-30
Durable child: `goldbach-g381-260830`
Logical session: `s_a10a00104e8287d10255525e`

## 0. Scope and reading discipline

Task: hostile-audit Route149 and G377 against the primary Fouvry–Shparlinski 2011 proof and the exact Route125 smooth box, focusing on the fixed inner coefficient / variable-cutoff interface.

Read independently:
- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G381.md`;
- Route149;
- G377 RESULT + TRACE, explicitly required by the task;
- Route125 / Route135 and hostile-certified exact smooth-box sources G273/G326;
- Route139 prime-peel anatomy;
- G349 only as a comparison for smooth separation;
- primary Fouvry–Shparlinski 2011 PDF, copied child-locally to `outputs/G381`.

No Lean/lake. No push. All project writes confined to `outputs/G381`.

Goldbach remains OPEN.

## 1. Primary source interface

Primary source:

Étienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), 285–314, DOI 10.4064/aa150-3-5.

Child-owned primary PDF SHA-256:
`dff49b00d5e506a73ecfeab2fd4ab3ccfdc8ed6f5774c939538ebfedae707cff`.

Printed pp.294–295 define

S(a,q,beta,L,M,(M_l))
 = sum_{1<=l<=L,(l,q)=1} | sum_{1<=m<=M_l,(m,q)=1} beta_m e_q(a overline{lm}) |,

where `(a,q)=1`, `1<=M_l<=M`, and **one fixed finite complex sequence** `beta=(beta_m)_{m<=M}` enters only through `||beta||_infty`.

Lemma 2.4, equation (2.3), for `L,M<=q`, gives the minimum of

1. `q^(1/8)L^(1/2)M^(1/2) J_L(q)^(1/8)J_M(q)^(1/8)`,
2. `q^(1/4)L^(3/4) J_M(q)^(1/4)`,
3. `q^(1/4)M^(3/4) J_L(q)^(1/4)`

times `||beta||_infty q^epsilon`.

Lemma 2.3, printed p.294, gives

`sum_{q~Q} J_K(q) << (K^2 Q + K^4)K^epsilon`.

The published Corollary 2.6 uses branch 3 and yields

`Q^(5/4)L^(1/2)M^(3/4) + Q L M^(3/4)`.

Using branch 2 and the identical Holder step gives

`Q^(5/4)L^(3/4)M^(1/2) + Q L^(3/4)M`.

The paper explicitly notes after Corollary 2.6 that the full Lemma 2.4 yields a series of other averaged estimates.

## 2. Exact Route125 primitive squarefree prime-peel component

At the root component

`Q=A=N^(1/2)`, `M=N^beta`, `P=N^tau`, `R=N^(beta-tau)`, `PR~M`.

The exact lifted box is

`-sum_{qb+mf=N} mu(q) kappa(m) [log b log f/log(mf)] W`, `kappa=mu*mu`.

In the primitive squarefree Route139 layer `m=u` is squarefree and

`kappa(u)=-(2/log u) sum_{p|u} kappa(u/p) log p`.

Writing `u=pr` gives the exact component, before Poisson,

`sum_{qb+pr f=N} mu(q) kappa(r) * [2 log p log b log f /(log(pr)log(prf))] * W`,

with `p` prime, `r` squarefree, `p not| r`, and the primitive component conditions later imposing `(N,q)=1` and primitive Poisson frequency `(j,q)=1`.

For fixed `(q,p,r)`, solve

`f == N overline{pr} (mod q)`.

Let `Phi_{q,p,r}(x)` denote the exact smooth `f=x` amplitude after substituting

`b=(N-prx)/q`,

including every dyadic cutoff and the exact normalized logarithmic factor above. Poisson gives

`(1/q) sum_j hat Phi_{q,p,r}(j/q) e_q(Nj overline{pr})`.

No approximation has occurred here.

## 3. The key repair: use bounded variation + the source M_l interface

Route149/G377 suggested a finite/Mellin separation so that the FS inner coefficient becomes fixed. That is legal, but it is not necessary and obscures the strongest source interface.

Define the normalized exact inner weight

`w_{q,p,j}(r) := F^(-1) hat Phi_{q,p,r}(j/q)`

on one fixed dyadic `r~R` cell.

### 3.1 Uniform variation bound

On the central/macroscopic Route125 support:
- `pr~M`, `x~F`, `prx` is a macroscopic additive share;
- `q~Q`, `b~B`, `qb` is the complementary macroscopic share;
- therefore `log(pr)`, `log(prx)`, and `log b` are all `asymp log N` up to fixed polylogarithmic factors;
- normalized derivatives of every smooth cutoff are polylogarithmic.

Differentiate under the Fourier integral. Crucially, the Fourier kernel

`e(-j x/q)`

has **no r-dependence**. Hence for each fixed derivative order,

`|r d/dr Phi_{q,p,r}(x)| <= (log N)^C`

on support, uniformly in `q,p,j`. Therefore

`||w_{q,p,j}||_infty + Var_{r~R}(w_{q,p,j}) <= (log N)^C`.

The bound is uniform even when `j` is larger than the natural material length; the frequency enters Fourier decay, but not the r-variation derivative.

### 3.2 Weighted FS lemma by Abel summation

For a fixed q, primitive numerator a, and outer l, let

`B_l(T)=sum_{m<=T,(m,q)=1} beta_m e_q(a overline{lm})`.

For any complex weight `w_l(m)` with

`V_l = ||w_l||_infty + Var(w_l)`, Abel summation gives

`|sum_m beta_m w_l(m)e_q(a overline{lm})| <= V_l max_T |B_l(T)|`.

For each l choose a maximizing cutoff `M_l`. This is **exactly** the variable-cutoff architecture in FS Lemma 2.4. Consequently the source lemma immediately extends to q- and l-dependent bounded-variation inner weights, at multiplicative cost `max_l V_l`, while the arithmetic coefficient sequence `beta_m` remains fixed.

This is the decisive theorem-interface repair.

Apply it with

`beta_r = kappa(r) 1_{r squarefree} 1_{R<r<=2R}`.

This sequence is independent of q and p, and

`||beta||_infty <= max_{r<=2R} tau(r) = N^o(1)`.

Thus the exact Route125 post-Poisson amplitude does **not** create a forbidden p- or q-dependent inner arithmetic coefficient. All such dependence is carried by a bounded-variation analytic weight and removed by Abel summation into the permitted `M_l` cutoffs.

This is stronger and cleaner than invoking G349-style multidimensional Mellin separation.

## 4. Outer prime enlargement is legal

After Abel summation, for each q and j the theorem-facing quantity is

`sum_{p~P, p prime,(p,q)=1} |sum_{r<=M_p,(r,q)=1} beta_r e_q(Nj overline{pr})|`

up to `N^o(1)` analytic factors.

Only now enlarge the nonnegative outer sum from primes `p~P` to all integers `l<=2P` coprime to q. The factor `log p` and all outer smooth weights are bounded by `(log N)^C` and are harmless outside the absolute value.

No Vaughan identity is used, so no prime-power correction is introduced. The enlargement is an inequality, not an arithmetic replacement of the prime-peel identity.

Because every claimed fixed-margin Route149 interval forces

`P < Q N^{-c}` and `R < Q N^{-c}`

for some `c>0`, one has `2P,2R<=q` for all `q~Q` and sufficiently large N. Thus the source hypothesis `L,M<=q` is genuinely satisfied.

## 5. Primitive numerator and fixed N

The phase numerator is `a=Nj` (or `-Nj` for negative frequency). The FS source requires `(a,q)=1`.

The certified component therefore restricts exactly to

`(N,q)=1`, `(j,q)=1`.

For each q the source takes `max_{(a,q)=1}`, so the numerator may depend adversarially on the fixed target N and on j. There is no averaging over N.

The squarefree q restriction and the coefficient `mu(q)` can be discarded only after taking the q-level absolute value; the resulting q-subfamily is bounded by the complete FS q-average.

Nonprimitive `(Nj,q)>1` layers remain outside the component and are not repaired here.

## 6. p|r diagonal

The fixed FS coefficient cannot contain the outer-dependent condition `p not| r`. Remove that condition before applying FS and subtract the added diagonal.

On the diagonal, write `r=ps`. Crude divisor bounds give, before the Poisson frequency restoration, at most

`Q R N^o(1)`

per frequency in the unnormalized FS scale. Including the Poisson factor and restoring the natural frequency family gives the physical bound

`Q R N^o(1)=N^(1/2+beta-tau+o(1))`.

Hence its exact target power margin is

`Delta_diag = 1/2 - beta + tau`.

Every open Route149 branch forces `Delta_diag>0` with fixed margin. Thus the diagonal is harmless but must be included in the final margin.

## 7. Frequency restoration and Fourier tail

For every fixed K,

`(1/q)|hat Phi_{q,p,r}(j/q)| <= (F/Q)(log N)^C (1+|j|F/Q)^(-K)`.

Let

`H=Q/F = N^(beta-1/2+o(1))`.

Fix a small `eta>0`. For

`1<=|j|<=H N^eta`,

the number of frequencies times the Poisson prefactor is

`(H N^eta)(F/Q)=N^eta`.

Thus the Route149/G377 exponents incur only `+eta`, which can be chosen arbitrarily smaller than the fixed theorem margin.

For `|j|>H N^eta`, take absolute values and use the displayed Fourier decay. The complete q,p,r absolute family has size at most

`Q P R N^o(1)=Q M N^o(1)=N^(1/2+beta+o(1))`.

Choosing K sufficiently large gives an arbitrary fixed power saving on this tail. Therefore the **entire** smooth nonzero-frequency primitive component can retain any target exponent margin strictly below the minimum of the FS margin and `Delta_diag`.

Positive/negative frequencies cost only a factor two. Dyadic q,p,r and frequency blocks cost only `N^o(1)`.

## 8. Exact FS branches and power margins

Set `L=P`, `M_FS=R`, with `Q=N^(1/2)`.

### Branch 3 / published Corollary 2.6

The two N-exponents are

`E31 = 5/8 + 3 beta/4 - tau/4`,
`E32 = 1/2 + 3 beta/4 + tau/4`.

The branch is power-saving exactly on

`3 beta - 3/2 < tau < 2 - 3 beta`.

Its exact N-exponent margin is

`Delta3(beta,tau) = (1/4) min{tau-(3beta-3/2), (2-3beta)-tau}`.

### Branch 2 companion

The two N-exponents are

`E21 = 5/8 + beta/2 + tau/4`,
`E22 = 1/2 + beta - tau/4`.

The branch is power-saving exactly on

`4 beta - 2 < tau < 3/2 - 2 beta`.

Its exact N-exponent margin is

`Delta2(beta,tau) = (1/4) min{tau-(4beta-2), (3/2-2beta)-tau}`.

The best FS margin is

`Delta_FS = max(Delta3,Delta2)`

over the positive branches.

The first symmetric branch of Lemma 2.4 averages to four terms. Its region is

`beta<9/16`, `4beta-2<tau<2-3beta`,

which is contained in the overlap of the two asymmetric branches, so it adds no new cell.

Each asymmetric interval is nonempty exactly for `beta<7/12`; they overlap exactly for `beta<4/7`.

### Full corrected primitive-component margin

For every fixed point in the Route149 union and every

`0<delta<min(Delta_FS, Delta_diag)`,

after choosing the FS epsilon and the frequency cutoff eta sufficiently small and the Fourier-tail integration order sufficiently large, the complete smooth primitive-squarefree prime-peel component satisfies

`O(N^(1-delta))`.

This is the strongest clean fixed-power statement certified here.

## 9. Exact checkpoints

At `beta=10/19` the union is

`3/38 < tau < 17/38`.

At `beta=13/24` the union is

`1/8 < tau < 5/12`.

At `beta=4/7` the two open components touch at `tau=2/7`; equality has no fixed power saving.

At `beta=7/12` each component collapses to an endpoint, so the strict theorem region ends.

`CHECKER.py` verifies these rational identities, the exact exponent margins, the first-branch containment, the automatic `P,R<Q` source-length conditions, and positivity of the p|r diagonal margin on interior test points.

## 10. Classification / final audit verdict

- FS Lemmas 2.3–2.4 / Corollary 2.6: **literature, primary checked**.
- Route149/G377 arithmetic windows: **correct**.
- G377 statement that the exact smooth weight can be reduced to the FS class: **correct after a stronger explicit repair** — use bounded variation + Abel summation + the source `M_l` cutoffs.
- Need for a multidimensional Mellin decomposition of the post-Poisson weight: **not necessary**.
- Fixed inner arithmetic coefficient: **certified** as `beta_r=kappa(r)1_sqfree1_{r~R}`, independent of p and q.
- q/p dependence: **analytic only**, absorbed by bounded variation / outer absolute values.
- fixed adversarial N: **legal on the primitive component** through `max_a`.
- nonprimitive numerator, nonreduced gcd, squarepart, and `u=1` layers: **OPEN / outside scope**.
- whole Route125/H5 deletion: **NOT CLAIMED**.
- Goldbach: **OPEN**.

## Freeze / validation record

Final `RESULT.md` SHA-256:
`c763b78f0b62417a76e487c764120defce6be0f4d2174adeb76d75fb55ed0af9`

Validation before freeze:
- `CHECKER.py`: PASS (`OK: G381 exact FS windows, margins, source-length implications, overlap, and p|r diagonal margins verified`).
- UTF-8/control-character audit: PASS after cleaning only `pdftotext` control bytes in the child-owned primary-source text extraction; `RESULT.md` required no repair.
- secret scan under `outputs/G381`: no findings.
- scoped git status before hash: only child-owned files under `outputs/G381`.
- no Lean/lake; no push.

`RESULT.md` is frozen at the hash above. Do not edit it except by an explicitly requested new revision.
