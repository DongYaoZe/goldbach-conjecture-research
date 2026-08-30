# G396 RESULT — direct FS Lemma-2.7 deletion for one-medium-prime × short residual H5 anatomy

Date: 2026-08-30  
Durable child: `goldbach-g396-260830`  
Logical session: `s_b87b6eee3f4ac7faf181e604`

## Verdict

**POSITIVE NEW COMPONENT/ANATOMY ATTACHMENT INSIDE THE TASK'S SELECTOR-COMPRESSED SQUAREFREE ROOT; hostile duplication still required before parent promotion. Goldbach remains OPEN.**

In the selector-compressed survivor requested by G396, let
\[
\frac{15}{28}<\beta<\frac{13}{24},
\qquad
u=pr\asymp N^\beta,
\]
where the unique possible medium survivor prime satisfies
\[
P=N^\tau,
\qquad
b:=\frac32-2\beta\le \tau\le c:=12\beta-6,
\]
and the residual has
\[
R=N^\rho,
\qquad
\rho=\beta-\tau,
\qquad
r\le N^a,
\qquad
a:=3\beta-\frac32.
\]
All displayed theorem inequalities below are used with a fixed positive margin.

The decisive input is not another prime-only theorem and not the already-certified direct FS Corollary-2.6 orientation. It is the **unbalanced pointwise double-reciprocal estimate Fouvry–Shparlinski 2011, Lemma 2.7, printed p.296**. Put the medium prime in the outer FS variable and keep the entire signed residual in the arbitrary inner coefficient. After summing the complete reduced-modulus family and restoring the Route125 material-frequency normalization, Lemma 2.7 gives
\[
\boxed{
\mathcal T_{p,r}
\ll N^{o(1)}
\left(QPR^{1/2}+Q^{5/4}P^{1/2}R\right),
\qquad Q=N^{1/2}.
}
\tag{396.1}
\]
Thus the two physical `N`-exponents are
\[
\boxed{E_1=\frac12+\frac\beta2+\frac\tau2,}
\qquad
\boxed{E_2=\frac58+\beta-\frac\tau2.}
\tag{396.2}
\]
Consequently the exact fixed-power Lemma-2.7 window is
\[
\boxed{2\beta-\frac34<\tau<1-\beta.}
\tag{396.3}
\]

Throughout the G396 beta interval,
\[
b-\left(2\beta-\frac34\right)
=\frac94-4\beta>0,
\]
so the lower Lemma-2.7 inequality is automatic on the whole medium collar. The only new boundary is therefore
\[
\tau<1-\beta.
\]
The medium upper endpoint meets this line at
\[
c=1-\beta
\iff 12\beta-6=1-\beta
\iff
\boxed{\beta=\frac7{13}}.
\tag{396.4}
\]

Hence G396 proves the following new deletion inside the stated selector-compressed squarefree H5 anatomy:

\[
\boxed{
\frac{15}{28}<\beta<\frac7{13}
\quad\Longrightarrow\quad
\text{the entire one-medium-prime anatomy }b\le\tau\le c
\text{ is power-saving.}
}
\tag{396.5}
\]

For
\[
\boxed{\frac7{13}<\beta<\frac{13}{24},}
\]
the same theorem deletes
\[
\boxed{b\le\tau<1-\beta,}
\tag{396.6}
\]
and leaves only the sharply localized upper collar
\[
\boxed{1-\beta\le\tau\le12\beta-6.}
\tag{396.7}
\]
Its width is
\[
\boxed{13\beta-7,}
\tag{396.8}
\]
which grows from `0` at `beta=7/13` to the limiting width `1/24` at `beta=13/24`.

The nonprimitive phase descent does **not** reopen a gap in (396.3): good descent improves both Lemma-2.7 powers, while sufficiently deep descent is trivially power-saving. Fixed adversarial `N` remains pointwise throughout.

A further useful negative fact is that the adjective “ultra-smooth residual” supplies no additional uniform factorization once the task has already imposed `r<=N^a`: every prime divisor of `r` is automatically at most `r<=N^a`. In particular the residual may itself be prime. Thus the surviving collar (396.7) cannot be closed merely by asserting divisor abundance or a second balanced factorization of `r`.

A clean missing theorem target is isolated below. A Baker-compatible signed-residual gain of only
\[
\boxed{R^{-1/24-\varepsilon}}
\]
on Baker's **second** term, with the first Baker term retained, would close the entire remaining one-medium collar uniformly up to every fixed margin below `beta=13/24`.

This is not a whole-H5 theorem, does not settle the all-tiny core, and does not prove Goldbach.

---

## 1. Exact selector-compressed geometry

The task starts from the post-Route153/Route154 survivor shape in
\[
15/28<\beta<13/24.
\]
Write
\[
a=3\beta-\frac32,
\qquad
b=\frac32-2\beta,
\qquad
c=12\beta-6.
\tag{396.9}
\]
A non-all-tiny surviving squarefree fiber has
\[
\boxed{u=pr,\qquad N^b\lesssim p\lesssim N^c,\qquad r\lesssim N^a,}
\tag{396.10}
\]
with at most one medium prime, because
\[
2b-\beta=3-5\beta>0
\]
throughout `beta<13/24<3/5`.

If `p=N^{\tau+o(1)}`, then physically
\[
R=N^{\rho},\qquad \rho=\beta-\tau.
\tag{396.11}
\]
At the lower medium edge,
\[
\rho=\beta-b=3\beta-\frac32=a,
\]
and for larger `tau` the residual is even shorter.

The separate statement “every prime factor of `r` is tiny, at most `N^a`” is therefore **logically redundant** once `r<=N^a`: any divisor of `r` is at most `r`. This matters strategically. There is no forced lower bound on `omega(r)` and no guaranteed internal divisor window. A legal proof must exploit the short **whole residual variable**, not pretend that it necessarily has many tiny factors.

---

## 2. Primary theorem: Fouvry–Shparlinski Lemma 2.7

Primary source independently inspected:

Étienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. **150.3** (2011), 285–314, DOI `10.4064/aa150-3-5`.

Relevant exact source locations:

- Lemma 2.3, printed p.294;
- Lemma 2.4, printed p.295;
- Corollary 2.6, printed pp.295–296;
- **Lemma 2.7, printed p.296**;
- Theorem 3.3, printed p.301 and proof pp.302–303.

The source double sum is
\[
S(a,q,\gamma,L,M,(M_\ell))
=
\sum_{\ell\le L\atop(\ell,q)=1}
\left|
\sum_{m\le M_\ell\atop(m,q)=1}
\gamma_m e_q(a\overline{\ell m})
\right|,
\tag{396.12}
\]
where

- `(a,q)=1`;
- `L,M<=q`;
- `1<=M_ell<=M` may depend on the outer row;
- `gamma_m` is an arbitrary complex inner coefficient sequence;
- the estimate depends on it only through `||gamma||_infty`.

Lemma 2.7 states
\[
\boxed{
S(a,q,\gamma,L,M,(M_\ell))
\ll
\|\gamma\|_\infty q^\varepsilon
\left(LM^{1/2}+q^{1/4}L^{1/2}M\right).
}
\tag{396.13}
\]
It is valid for arbitrary integer modulus, not only prime modulus.

For comparison, Route153 used Lemma 2.4 plus Lemma 2.3/Corollary 2.6. G396 uses the distinct **unbalanced direct bound (396.13)**.

---

## 3. Exact theorem map to the one-medium residual

Work first on a primitive reduced Route125 root block
\[
Q=A=N^{1/2}.
\]
After the cube-free prime peel and the standard smooth separation, the nonzero reciprocal phase is
\[
e_q(Kj\overline{pr}),
\tag{396.14}
\]
with fixed adversarial `N` contained in `K`, and with the material Poisson frequency `j`.

Take
\[
L=P,\qquad M=R.
\]
The residual coefficient can contain all of the following without breaking the FS interface:

- `kappa(r)` and squarefree support;
- the selector/no-medium-residual condition;
- any deterministic tiny-prime support restriction;
- dyadic localization in `r`.

Indeed it remains one fixed one-variable coefficient `gamma_r`, independent of the outer prime, modulus and frequency, and
\[
|\gamma_r|\le |\kappa(r)|\le\tau(r)=N^{o(1)}.
\tag{396.15}
\]

The exact Route125 analytic weight does depend on `(q,p,j,r)`, but the already source-audited bounded-variation/Abel interface applies: variation in the inner `r` variable is polylogarithmic, and Abel summation converts it into the source's legal row cutoffs `M_p`. Outer smooth weights cost only `N^{o(1)}`. Only after the inner signed absolute value is formed do we enlarge the outer prime set to all integers `ell`; this is legal and loses no polynomial factor.

In the G396 medium geometry,
\[
P,R<Q
\]
with fixed margin: `tau<c<1/2` away from the endpoint and `rho<=a<1/8`. Thus the literal `L,M<=q` hypothesis of Lemma 2.7 holds.

For a fixed primitive `j`, summing (396.13) over the complete `q~Q` family gives
\[
\sum_{q\sim Q} S_q
\ll N^{o(1)}
\left(QPR^{1/2}+Q^{5/4}P^{1/2}R\right),
\]
which is (396.1).

### Poisson frequency restoration

At the root scale the material frequency length is
\[
H\asymp \frac{AM}{N}=N^{\beta-1/2+o(1)},
\]
while the Poisson prefactor is `H^{-1}` at the power level. As in the certified Route153 weight audit, truncate at `H N^eta`, choose `eta` below the fixed theorem margin, and use rapid Fourier decay for the tail. Hence the full material-frequency family changes (396.1) only by `N^{o(1)}` / an arbitrarily small fixed auxiliary power.

No average over the Goldbach target is introduced.

---

## 4. Exact exponent region and the new `7/13` breakpoint

Using `rho=beta-tau`, (396.1) gives
\[
E_1
=\frac12+\tau+\frac{\beta-\tau}{2}
=\frac12+\frac\beta2+\frac\tau2,
\]
\[
E_2
=\frac58+\frac\tau2+\beta-\tau
=\frac58+\beta-\frac\tau2.
\]
Thus
\[
E_1<1\iff \tau<1-\beta,
\]
\[
E_2<1\iff \tau>2\beta-\frac34.
\]
This proves (396.3).

The lower medium endpoint satisfies
\[
b-\left(2\beta-\frac34\right)
=\frac94-4\beta>0
\]
for every `beta<9/16`, hence throughout G396.

At the upper medium endpoint,
\[
c<1-\beta
\iff 13\beta<7.
\]
Therefore the entire medium collar is inside the new theorem exactly on
\[
15/28<\beta<7/13.
\]

Useful exact landmarks are:

- `beta=15/28`: `b=c=3/7`; the two Lemma-2.7 exponents are `55/56` and `53/56`;
- `beta=7/13`: `b=11/26`, `c=1-beta=6/13`; the first exponent reaches `1` only at the upper endpoint;
- `beta=13/24`: `b=5/12`, `c=1/2`, while the new upper line is `11/24`; at `tau=b`, the exponents are `47/48` and `23/24`.

Equality lines are transition collars; no fixed-power endpoint claim is made.

---

## 5. Exact second selector upgrades the tagged bound to the one-medium fiber

The Lemma-2.7 estimate is initially a tagged-prime estimate. In the present anatomy it can be upgraded without reintroducing bad tiny tags.

Let `G_7` be a deterministic union of dyadic medium-prime cells lying a fixed distance inside (396.3), and for squarefree `u` put
\[
\Omega_{G_7}(u)=\#\{p\mid u:p\in G_7\}.
\]
Use the exact partition
\[
\lambda_p(u)=
\begin{cases}
1_{G_7}(p)/\Omega_{G_7}(u),&\Omega_{G_7}(u)>0,\\
1/\omega(u),&\Omega_{G_7}(u)=0.
\end{cases}
\tag{396.16}
\]
Then `sum_{p|u} lambda_p(u)=1` and, because squarefree `kappa(u)=-2kappa(u/p)`, exactly
\[
\kappa(u)=-2\sum_{p\mid u}\lambda_p(u)\kappa(u/p).
\tag{396.17}
\]

For a selected `p in G_7`, writing `u=pr`,
\[
\lambda_p(pr)=\frac1{1+\Omega_{G_7}(r)}.
\tag{396.18}
\]
In the G396 one-medium anatomy there is at most one medium prime and all factors of `r` are outside `G_7`; hence
\[
\Omega_{G_7}(r)=0,
\qquad
\lambda_p(pr)=1.
\]
All bad tiny tags of the same `u` receive weight zero. The inner residual coefficient is simply the one-variable divisor-bounded sequence already admitted by Lemma 2.7.

Therefore (396.5)–(396.6) are statements about the **whole one-medium `u`-fiber inside the task's selector-compressed squarefree root**, not merely about one favorable tag.

This does not say anything about the separate all-tiny fiber.

---

## 6. Coprimality and `p|r`

The squarefree decomposition has `p\nmid r`. In the present geometry this coupling is even easier than in Route153. Since
\[
\tau\ge b>\rho
\]
with fixed margin throughout the one-medium branch, eventually `p>r`; hence `p|r` is impossible unless `r=0`, which never occurs. Thus no polynomial diagonal restoration is needed.

The reciprocal conditions `(p,q)=(r,q)=1` are exactly those in the FS sum. Restrictions involving fixed descent factors may be kept in the inner coefficient or removed after the source absolute value at `N^{o(1)}` cost.

---

## 7. Nonprimitive phase descent is completely harmless in the new window

Let
\[
D=(Kj,q)=N^{\lambda+o(1)},
\qquad q=Dq',
\qquad q'\asymp N^{1/2-\lambda}.
\]
After exact descent,
\[
e_q(Kj\overline{pr})
=e_{q'}\!\left(\frac{Kj}{D}\overline{pr}\right),
\tag{396.19}
\]
and the new numerator is primitive modulo `q'`.

For each fixed `j`, the possible `D|Kj` form only an `N^{o(1)}` divisor family; summing over all material `j` retains an average divisor multiplicity `N^{o(1)}`.

### 7.1 Good descended-modulus branch

If
\[
\lambda\le\frac12-\tau,
\]
then `P<=q'`. Since `R<P`, also `R<=q'`; Lemma 2.7 applies literally to the descended modulus family. The number of descended moduli is `Q/D`, so the two exponents become
\[
\boxed{E_1(\lambda)=E_1(0)-\lambda,}
\]
\[
\boxed{E_2(\lambda)=E_2(0)-\frac54\lambda.}
\tag{396.20}
\]
Positive descent only helps.

### 7.2 Deep descent where `P>q'`

If
\[
\lambda>\frac12-\tau,
\]
use the trivial complete descended family bound
\[
\ll (Q/D)PR\,N^{o(1)}.
\]
Its exponent is
\[
E_{\rm triv}=\frac12-\lambda+\beta.
\]
But (396.3) has `tau<1-beta`, so
\[
\frac12-\tau>\beta-\frac12.
\]
Therefore every `lambda>1/2-tau` satisfies
\[
E_{\rm triv}<1.
\tag{396.21}
\]
Thus the nonprimitive phase line introduces **no gap at all** in the new Lemma-2.7 window.

This also verifies fixed-`N` legality: after descent, the primary source is uniform in every primitive numerator. No target average is used.

---

## 8. Why the requested alternative mechanisms do not extend (396.3)

### 8.1 Baker / prime-specific reciprocal theorem

Baker 2012, Theorem 2, printed p.352, gives for `Q^{1/2}<=P<=2Q`
\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;P)|
\ll
(Q^{11/10}P^{4/5}+QP^{11/12})Q^\varepsilon.
\]
Restoring `r` absolutely gives the primitive physical exponents
\[
B_1=\frac{11}{20}+\beta-\frac\tau5,
\qquad
B_2=\frac12+\beta-\frac\tau{12}.
\tag{396.22}
\]
The second term is saving iff
\[
\tau>12\beta-6=c.
\]
Thus Baker begins only **strictly above** the G396 medium survivor collar; at `tau=c` it is exactly critical.

Fouvry–Shparlinski Theorem 3.3 is weaker after the same absolute residual restoration and gives no medium extension.

### 8.2 Reversing the Lemma-2.7 variables

Put the residual in the outer variable and the prime in the inner variable. Summing over `q` gives
\[
QRP^{1/2}+Q^{5/4}R^{1/2}P.
\]
The second physical exponent is
\[
\frac58+\frac\beta2+\frac\tau2<1
\iff
\tau<\frac34-\beta,
\]
which is incompatible with the medium range `tau>=b` throughout G396. Therefore only the orientation used in (396.1) is useful.

### 8.3 Maynard factorability

Maynard's primary Type-II/Zhang proposition factors the **physical progression modulus** as `q=q_1q_2` (or `q_1q_2q_3` in another proposition). The factors of the residual product `r` are summation variables, not factors of the pre-Poisson physical modulus. Additive reciprocity can rewrite the phase with denominator `pr`, but it does not turn the Route125 equation into Maynard's product-progression discrepancy modulo `pr`; undoing Poisson restores the original modulus `q`.

Hence tiny-factorization of `r` is not a new Maynard modulus factorization. The genuinely factorable physical-`q` anatomy is already the separate Route138/142 mechanism.

### 8.4 Reciprocity / Möbius / dispersion / spectral

Additive reciprocity changes the reciprocal denominator from `q` to `pr\asymp N^beta` and leaves a Möbius-type `q` sum of native length `N^{1/2}`. Since `beta>1/2`, the modulus is longer than that signed variable by a fixed power; the previously audited Deng-type Möbius reciprocal theorem requires the opposite length relation. Thus reciprocity does not create a legal Deng attachment.

Generic multiplicative-character / Cauchy / large-sieve compression gives the already-audited exponent
\[
\frac34+\frac\beta2>1,
\]
independent of how `M=PR` is split. The short residual therefore does not repair the diagonal-scale barrier by generic spectral machinery.

Bettin–Chandee treats the `p,r` coefficients generically and is precisely the old Route135 wall, not a new use of the one-medium anatomy.

### 8.5 A second “good factor” inside `r`

No uniform theorem may assume that `r` has another factor of any positive power. Since `r<=N^a`, the condition `P^+(r)<=N^a` is automatic, and `r` may itself be prime. Thus a second-selector argument based on forced residual multifactorability has no valid starting premise.

---

## 9. Sharp remaining collar and weakest new theorem target

For
\[
\frac7{13}<\beta<\frac{13}{24},
\]
G396 leaves only
\[
1-\beta\le\tau\le c=12\beta-6.
\tag{396.23}
\]
The residual exponent lies in
\[
\boxed{6-11\beta\le\rho=\beta-\tau\le2\beta-1.}
\tag{396.24}
\]
At `beta=13/24` these limiting residual endpoints are `1/24` and `1/12`.

On this collar:

- Lemma 2.7's second term `E_2` still has a fixed power saving;
- Baker's first term `B_1` has a fixed power saving throughout every compact subset with `beta<13/24`;
- the only critical standard term is Baker's second term `QP^{11/12}R`.

Suppose a new theorem preserved Baker's first term and replaced the second restoration by
\[
R^{1-\sigma}QP^{11/12}.
\]
Then it would suffice that
\[
\boxed{
\sigma>rac{c-\tau}{12(\beta-\tau)}.
}
\tag{396.25}
\]
The right side is largest at the new lower edge `tau=1-beta`, where it is
\[
\boxed{
\sigma_*(\beta)
=
\frac{13\beta-7}{12(2\beta-1)}.
}
\tag{396.26}
\]
This is strictly increasing on `(7/13,13/24)` and satisfies
\[
0<\sigma_*(\beta)<\frac1{24},
\qquad
\lim_{\beta\to(13/24)^-}\sigma_*(\beta)=\frac1{24}.
\tag{396.27}
\]

Therefore a clean uniform theorem target is:

> **Baker-compatible signed-short-residual theorem target.** Uniformly in the fixed-target descended numerator/gcd/frequency families, bound the joint medium-prime × residual family by Baker's first term plus
> \[
> R^{1-1/24-\varepsilon}QP^{11/12}N^{o(1)}.
> \]
> The theorem need not provide square-root cancellation in `r`; an `R^{-1/24-epsilon}` gain is enough.

Such a theorem would close the full residual collar (396.23) up to fixed margins. No audited current theorem supplies it.

---

## 10. What this proves and what it does not

### Proved / literature-dependent within stated inputs

1. **Literature:** Fouvry–Shparlinski Lemma 2.7, p.296, with its exact arbitrary-inner-coefficient and length hypotheses.
2. **Proved theorem map:** the direct one-medium attachment (396.1)–(396.3).
3. **Proved exponent geometry:** new breakpoint `beta=7/13` and the deletion map (396.5)–(396.7).
4. **Proved selector lemma/application:** rerunning the exact good-divisor partition with the new Lemma-2.7 good cells upgrades the bound to the entire one-medium `u`-fiber in its covered region.
5. **Proved descent ledger:** all nonprimitive phase-gcd sizes are power-saving in the new window.
6. **Proved structural warning:** `r<=N^a` already makes `P^+(r)<=N^a` automatic; no residual multifactorability follows.
7. **Proved method-specific no-go:** prime-only Baker/FS black boxes, reversed Lemma-2.7 orientation, Maynard residual-factor substitution, reciprocity-to-Deng, and generic character/Cauchy machinery do not extend the remaining collar with their audited hypotheses.
8. **Open target:** Baker-compatible residual gain (396.25)–(396.27).

### Scope guardrail

The starting “selector-compressed survivor” is the task's Route154-style squarefree root input; its global promotion is separately subject to the project's hostile selector/integration audits. G396 does **not** claim:

- deletion of the separate all-tiny core;
- deletion of nonreduced physical-modulus anatomy outside the stated reduced interface;
- a complete H5 strip;
- the Goldbach conjecture.

**Goldbach remains OPEN.**
