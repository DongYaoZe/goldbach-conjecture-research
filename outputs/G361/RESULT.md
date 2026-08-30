# G361 RESULT — blind Fouvry–Shparlinski Route143 rederivation

Date: 2026-08-30  
Durable child: `goldbach-g361-260830`  
Logical session: `s_50c322a36895602dcb3e4c2b`

## Verdict

**PASS / PROVED COMPONENT LEMMA.**  I independently rederived the Route143 upper/giant peeled-prime claim without reading G355/G362/G363 `RESULT.md` or `TRACE.md`.

Let
\[
A=N^\alpha,\qquad M=N^\beta,
\]
and work in the exact Route125 logarithmic lift after the Route139 gcd/square-part/prime-peel decomposition.  Put
\[
g=(a,m),\qquad Q_0:=A/g,
\]
and consider the peeled genuine-prime dyadic component
\[
\boxed{P\ge Q_0.}
\]
For a fixed even target `N`, after exact primitive descent of the Poisson numerator, the complete such component is power-saving whenever
\[
\boxed{
A=N^{1/2}(\log N)^{O(1)},
\qquad
\frac{10}{19}<\beta<\frac{13}{24}
}
\]
with fixed margin from the upper endpoint.  More precisely, for every fixed `epsilon>0`, if
\[
\beta\le \frac{13}{24}-\epsilon,
\]
then the complete `P>=Q_0` peeled-prime component is
\[
\boxed{O_\epsilon(N^{1-c_\epsilon})}
\]
for some `c_epsilon>0`, up to the already harmless fixed/polylogarithmic smooth and dyadic factors.

The proof has two exhaustive post-descent branches:

1. when the peeled prime satisfies the Fouvry–Shparlinski range `P<=Q_1^(3/2)`, Theorem 3.3 gives the required modulus-average cancellation;
2. when `P>Q_1^(3/2)`, no exponential-sum cancellation is needed: a direct modulus-times-prime count is at most `P^(5/3+o(1))`, which remains `N^(65/72+o(1))` even at `beta=13/24` before the fixed-margin restriction.

Here `Q_1` is the **descended** primitive modulus scale.  Thus primitive descent does not create an uncovered giant-prime gap.

This is a **component theorem only**.  It does **not** prove a complete Route125/H5 box theorem up to `13/24`; the lower peeled-prime side, all-small-prime complement, `u=1` squarepart-only layer, and other unrecombined anatomy remain outside this statement.  Route135's zero mode stays closed and is not reopened.  Goldbach remains **OPEN**.

---

## 1. Exact primary theorem used

The only new deep analytic input is:

É. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, **Acta Arithmetica 150.3 (2011), 285–314**, DOI `10.4064/aa150-3-5`.

Cached primary PDF SHA-256:

```text
DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF
```

Printed p.296 defines
\[
S_q(a;x):=
\sum_{x<p\le2x\atop(p,q)=1}
 e_q(a\bar p),
\tag{1.1}
\]
where `q>=2` is an arbitrary integer, not necessarily prime.  The same page explicitly notes that one may replace the dyadic prime interval by `2<=p<=x`, with the same upper bounds up to a constant factor.

Printed p.301, **Theorem 3.3**, states that for every `xi>0`,
\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_\xi
\left(Q^{13/10}x^{3/5}+Q^{13/12}x^{5/6}\right)Q^\xi
}
\tag{1.2}
\]
uniformly for
\[
\boxed{1\le x\le Q^{3/2}.}
\tag{1.3}
\]

The theorem averages over the **modulus `q`**, not over the Goldbach target or an additive shift.  Its maximum allows the primitive numerator to depend arbitrarily on the modulus.  Composite moduli are explicitly allowed.

The theorem statement was independently checked both by text extraction and direct visual inspection of the primary PDF pages.

---

## 2. Exact Route139 prime-peel anatomy

Start from the hostile-certified Route125 lifted smooth box
\[
\mathcal S
=-\sum_{ab+mf=N}\mu(a)\kappa(m)
\frac{\log b\,\log f}{\log(mf)}W,
\qquad \kappa=\mu*\mu.
\tag{2.1}
\]

Extract
\[
g=(a,m),\qquad a=ga_0,\qquad m=gm_0,\qquad(a_0,m_0)=1.
\tag{2.2}
\]
On the support of `mu(a)kappa(m)`, `a` is squarefree and `m` is cube-free.  The exact overlap/square-part decomposition is
\[
g=hg_1,\qquad m_0=hm_1,\qquad m_1=uv^2,
\tag{2.3}
\]
with the inherited coprimalities, hence
\[
m=ghuv^2,\qquad \kappa(m)=\kappa(g_1)\kappa(u).
\tag{2.4}
\]

For squarefree `u>1`,
\[
\boxed{
\kappa(u)
=-\frac2{\log u}
\sum_{p\mid u}\kappa(u/p)\log p.
}
\tag{2.5}
\]
In a peeled dyadic cell write
\[
u=rp,\qquad p\text{ prime}.
\]
The sign `kappa(r)` is retained.  The factor
\[
\frac{2\log p}{\log(rp)}
\]
is a bounded smooth prime weight, not discarded.

A dependency-free finite check verified (2.5) for every squarefree `2<=u<1000`.

---

## 3. Poisson normalization: no missing frequency power

A solution to (2.1) requires `g|N`; write `N=gN_0`.  Then
\[
a_0b+m_0f=N_0,
\]
so
\[
f\equiv N_0\overline{m_0}\pmod{a_0}.
\tag{3.1}
\]

Poisson summation in the smooth `f` variable gives a prefactor
\[
\frac F{a_0}.
\tag{3.2}
\]
On a central/macroscopic Route125 cell,
\[
MF=N(\log N)^{O(1)},
\tag{3.3}
\]
and the material nonzero frequencies have length
\[
J=(\log N)^{O(1)}\frac{a_0}{F}
=(\log N)^{O(1)}\frac{AM}{gN}.
\tag{3.4}
\]
Consequently
\[
\boxed{
(F/a_0)J=(\log N)^{O(1)}.
}
\tag{3.5}
\]
No polynomial frequency multiplicity is omitted and no artificial polynomial saving is introduced.

The nonzero phase is exactly
\[
e_{a_0}\!\left((N/g)j\overline{m_0}\right)
=e_{a_0}\!\left((N/g)j\overline{hrv^2}\,\bar p\right).
\tag{3.6}
\]
The large Fourier-frequency tail is arbitrary-power small by repeated integration by parts.  The zero frequency `j=0` is already closed by Route135 and is not part of G361.

---

## 4. Primitive descent is exact and favorable

The numerator in (3.6) need not be primitive modulo `a_0`.  Define
\[
D=((N/g)j,a_0),\qquad a_0=Dq'.
\tag{4.1}
\]
Since `hrv^2` is a unit modulo `a_0`, it does not affect this gcd.  Removing `D` from the numerator gives a primitive `K'` modulo `q'`, and
\[
\boxed{
e_{a_0}(DK'\bar p)=e_{q'}(K'\bar p).
}
\tag{4.2}
\]

For fixed `N,g,j`,
\[
D\mid (N/g)j,
\]
so the number of possible descent values is `N^{o(1)}`.  For fixed `D`, `a_0=Dq'` maps injectively to the descended modulus.  All squarefree, coprimality and fixed-target restrictions select only a subset of the modulus family, and the nonnegative full modulus sum in (1.2) dominates this subset.

Let
\[
Q_0:=A/g,\qquad D=N^\sigma,\qquad
Q_1:=Q_0/D=N^{\alpha-\delta-\sigma}.
\tag{4.3}
\]
The component under audit is defined before descent by
\[
P\ge Q_0.
\tag{4.4}
\]
Therefore automatically
\[
P\ge Q_1.
\tag{4.5}
\]
The only possible Fouvry–Shparlinski range failure is thus at the **upper** end `P>Q_1^(3/2)`.

A finite modular diagnostic independently verified (4.2) on a large collection of small moduli and units.

---

## 5. Smooth prime weights fit Theorem 3.3

For fixed outer anatomy, the peeled-prime coefficient consists of the factor `log p/log(rp)`, smooth dyadic/tensor cutoffs, the smooth Poisson Fourier amplitude, and at most polylogarithmic Mellin oscillation after the established Route125 separation.  Uniformly on `p~P`, its normalized variation satisfies
\[
\|w_q\|_\infty+P\|w'_q\|_\infty
\le(\log N)^{O(1)}.
\tag{5.1}
\]

Using the initial-sum version explicitly permitted on printed p.296 and Abel summation, Theorem 3.3 therefore gives
\[
\boxed{
\sum_{q'\sim Q_1}
\left|
\sum_{p\sim P}w_{q'}(p)e_{q'}(a_{q'}\bar p)
\right|
\ll
(\log N)^{O(1)}
\left(Q_1^{13/10}P^{3/5}+Q_1^{13/12}P^{5/6}\right)Q_1^\xi
}
\tag{5.2}
\]
for arbitrary primitive `a_{q'}`, whenever
\[
P\le Q_1^{3/2}.
\tag{5.3}
\]

The weight may depend on the modulus: the Abel inequality is applied for each modulus first, and the theorem's `max_(a,q)=1` and modulus sum are then used uniformly at each integration endpoint.

The exact prime-peel anatomy also excludes finitely many primes dividing fixed outer factors.  Extending to the theorem's full `(p,q')=1` prime family and subtracting those exceptional primes costs only a subcritical `N^{\beta+o(1)}` majorant after the outer families are restored, hence does not affect the claimed range.

---

## 6. Complete residual `r/v` restoration

Write
\[
A=N^\alpha,\quad M=N^\beta,\quad
 g=N^\delta,\quad h=N^\eta,\quad
 v=N^\nu,\quad r=N^\rho,\quad
 D=N^\sigma,\quad p=N^\tau.
\]
The physical relation `m=ghrpv^2` gives
\[
\boxed{
\tau=\beta-\delta-\eta-2\nu-\rho.
}
\tag{6.1}
\]

After the Poisson cancellation (3.5), Fouvry–Shparlinski already sums the complete descended modulus and prime families.  The only polynomial outer restoration is
\[
V=N^\nu,
\qquad
\sum_{r\sim R}|\kappa(r)|
\le\sum_{r\sim R}\tau(r)
\ll R\log N=N^{\rho+o(1)}.
\tag{6.2}
\]
The `g|N`, `h|g`, descent-`D`, dyadic, frequency-sign and smooth/Mellin families cost only `N^{o(1)}`.  No `r`- or `v`-cardinality factor is omitted.

---

## 7. Fouvry–Shparlinski-valid branch

Assume first
\[
P\le Q_1^{3/2}.
\tag{7.1}
\]
After (6.2), the two theorem terms have exponents
\[
E_1=
\frac{13}{10}(\alpha-\delta-\sigma)
+\frac35\tau+\rho+\nu,
\tag{7.2}
\]
\[
E_2=
\frac{13}{12}(\alpha-\delta-\sigma)
+\frac56\tau+\rho+\nu.
\tag{7.3}
\]

The component condition `P>=Q_0=A/g` gives
\[
\tau\ge\alpha-\delta.
\]
Using (6.1),
\[
\boxed{
\rho\le\beta-\alpha-\eta-2\nu.
}
\tag{7.4}
\]
Both (7.2) and (7.3) increase with `rho` after substituting (6.1), so the worst block is the smallest allowed upper peeled prime, `P~Q_0`.  Hence
\[
\boxed{
E_1\le
\beta+\frac9{10}\alpha
-\frac{19}{10}\delta-\eta-\nu
-\frac{13}{10}\sigma,
}
\tag{7.5}
\]
\[
\boxed{
E_2\le
\beta+\frac{11}{12}\alpha
-\frac{23}{12}\delta-\eta-\nu
-\frac{13}{12}\sigma.
}
\tag{7.6}
\]
Every nontrivial gcd, square-part, or primitive-descent power improves the estimate.  The primitive squarefree layer is worst.

At `A=N^(1/2)(log N)^O(1)`,
\[
E_1\le\beta+\frac9{20}+o(1),
\qquad
E_2\le\beta+\frac{11}{24}+o(1).
\tag{7.7}
\]
At the candidate endpoint `beta=13/24`,
\[
E_1=\frac{119}{120}<1,
\qquad
E_2=1.
\tag{7.8}
\]
Thus the second Fouvry–Shparlinski term is binding and every fixed
\[
\boxed{\beta<13/24}
\]
has a fixed power saving in this branch.

---

## 8. The `P>Q_1^(3/2)` branch closes trivially

Now assume
\[
P>Q_1^{3/2}.
\tag{8.1}
\]
Then
\[
Q_1<P^{2/3}.
\tag{8.2}
\]
For fixed outer variables use no cancellation:
\[
\sum_{q'\sim Q_1}
\left|
\sum_{p\sim P}w_{q'}(p)e_{q'}(a_{q'}\bar p)
\right|
\ll (Q_1+1)P(\log N)^{O(1)}
\ll P^{5/3}(\log N)^{O(1)}.
\tag{8.3}
\]
The `+1` covers the tiny descended-modulus endpoint and does not change the exponent.

After restoring `r,v`,
\[
E_{\rm giant}
=\frac53\tau+\rho+\nu.
\tag{8.4}
\]
Using (6.1),
\[
E_{\rm giant}
=
\frac53\beta-\frac53\delta-\frac53\eta
-\frac73\nu-\frac23\rho
\le\frac53\beta.
\tag{8.5}
\]
At the upper candidate boundary,
\[
\frac53\cdot\frac{13}{24}
=\frac{65}{72}<1.
\tag{8.6}
\]
Therefore the post-descent theorem-inaccessible branch has ample power saving.  This proves that primitive descent does **not** leave an uncontrolled “too giant” residue inside the original `P>=Q_0` component.

---

## 9. Exact `13/24` boundary and relation to `10/19`

At `alpha=1/2`, (7.5) requires only
\[
\beta<\frac{11}{20},
\]
whereas (7.6) requires
\[
\boxed{
\beta<\frac{13}{24}.
}
\tag{9.1}
\]
Since `13/24<11/20`, (9.1) is binding.

The number `10/19` does not enter the Route143 proof.  It is the hostile-certified Route135 complete-box boundary.  Route143 therefore extends the deleted **upper/giant peeled-prime component** across the interval
\[
\boxed{
\frac{10}{19}<\beta<\frac{13}{24}
}
\tag{9.2}
\]
at square-root `A`, but does not assert that every anatomy in this exterior interval has been deleted.

---

## 10. Fixed target, signs, and prohibited shortcuts

The even target `N` is fixed adversarially throughout.  No theorem averaging over targets or additive shifts is substituted.  Fouvry–Shparlinski averages only over the already-present descended modulus variable.  The fixed target enters the phase numerator; after exact primitive descent this numerator is legally handled by the theorem's maximum over all primitive residues.

The Möbius/`kappa` signs are retained through the exact identity (2.5).  Absolute values are introduced only after the outer anatomy has been fixed and the theorem-facing modulus/prime family is reached, where (1.2) itself supplies an `L^1` modulus bound.  The residual `r,v` families are then restored explicitly.

No use is made of withdrawn DRZ arXiv:2601.00292 v1.

---

## 11. Parent-safe theorem statement

> **Route143 upper/giant peeled-prime component lemma.**  Fix `epsilon>0`.  In a central/macroscopic Route125 logarithmically lifted smooth box with `A=N^(1/2)(log N)^O(1)` and `M=N^beta`, perform the exact Route139 cube-free square-part decomposition and prime peel.  For every peeled-prime dyadic block satisfying `P>=A/g`, carry out exact primitive descent `D=((N/g)j,a_0)`, `q'=a_0/D`.  The portion with `P<=q'^(3/2)` is bounded, after the complete Poisson and `r,v` ledger is restored, by Fouvry–Shparlinski 2011 Theorem 3.3 with worst exponents `beta+9/20` and `beta+11/24`; all positive gcd/square/descent powers improve these exponents.  The complementary `P>q'^(3/2)` portion is bounded directly by `N^(5beta/3+o(1))`.  Consequently the complete `P>=A/g` peeled-prime component is `O_epsilon(N^(1-c_epsilon))` for some `c_epsilon>0` whenever `beta<=13/24-epsilon`.  In particular this component is deleted throughout every fixed-margin interval `10/19<beta<13/24`.  The statement is pointwise in the fixed even target `N`; it is a component lemma only and does not delete the lower peeled-prime/all-small/squarepart-only remainder or prove the full H5 box theorem.  Goldbach remains open.

---

## 12. Classification

| item | G361 verdict |
|---|---|
| Route139 square/cube-free decomposition and prime-peel identity | **PROVED / rechecked** |
| Poisson prefactor `F/a_0` and material frequency count `a_0/F` | **PROVED / cancel to polylog** |
| nonzero peeled phase `e_{a_0}((N/g)j overline{hrv^2} bar p)` | **PROVED exact** |
| primitive descent to `q'=a_0/D` | **PROVED exact** |
| number of descent values `D` | **`N^{o(1)}` pointwise in fixed `N`** |
| Fouvry–Shparlinski 2011 Theorem 3.3 statement | **PRIMARY SOURCE VERIFIED** |
| composite descended moduli allowed | **YES** |
| theorem averages target/shift | **NO; averages modulus only** |
| smooth prime weights | **LEGAL by Abel summation with polylog variation** |
| residual `r` and squarepart `v` family counts | **RESTORED** |
| FS-valid `P<=Q_1^(3/2)` upper/giant component | **POWER-SAVING for `beta<13/24` at `alpha=1/2`** |
| post-descent `P>Q_1^(3/2)` branch | **POWER-SAVING trivially; `<=N^(5beta/3+o(1))`** |
| exact upper boundary | **`13/24`, second FS term binding** |
| complete original `P>=Q_0` peeled-prime component below `13/24` | **PROVED COMPONENT LEMMA** |
| whole Route125/H5 exterior box below `13/24` | **NOT PROVED** |
| Goldbach conjecture | **OPEN** |

## Bottom line

The Route143 claim survives a blind independent rederivation.  Fouvry–Shparlinski 2011 Theorem 3.3 attaches cleanly after exact primitive descent, and the modulus descent is actually favorable in the theorem-valid branch.  The only branch outside the theorem's condition, `P>Q_1^(3/2)`, is much easier and is killed by the elementary `P^(5/3+o(1))` modulus-times-prime bound after all residual families are restored.  Thus the entire **upper/giant peeled-prime component** really is power-saving for square-root `A` and fixed `beta<13/24`, including the new exterior interval above Route135's `10/19` wall.  The remaining lower-prime and other anatomical complements are still open, so there is no Goldbach proof here.
