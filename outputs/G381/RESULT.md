# G381 RESULT — Route149 direct FS attachment survives, with a stronger exact weight-class lemma

Date: 2026-08-30
Durable child: `goldbach-g381-260830`

## Verdict

**POSITIVE HOSTILE AUDIT, WITH A SHARPER THEOREM-INTERFACE FORMULATION. Goldbach remains OPEN.**

Route149/G377’s direct Fouvry–Shparlinski Lemma-2.4 component is valid on the stated **primitive squarefree** Route125 prime-peel anatomy. The most dangerous issue — that the exact post-Poisson Route125 amplitude depends on `(q,p,r,j,N)` while FS Lemma 2.4 requires one fixed inner coefficient sequence — can be resolved without any illicit coefficient freezing and without needing a multidimensional Mellin approximation of the transformed weight.

The clean mechanism is:

1. keep the exact post-Poisson amplitude;
2. regard it, for fixed `(q,p,j)`, as a bounded-variation function of `r`;
3. use Abel summation in `r`;
4. use the source’s **variable upper cutoffs `M_l`** to encode the resulting `p`-dependent maximizing partial sum.

The arithmetic inner sequence is then exactly

\[
\boxed{\beta_r=\kappa(r)\,1_{r\ \mathrm{squarefree}}1_{R<r\le2R},\qquad \kappa=\mu*\mu,}
\]

and is independent of both the outer variable `p` and the modulus `q`.

Thus the core Route149 windows are certified:

\[
\boxed{3\beta-\frac32<\tau<2-3\beta}
\]

and

\[
\boxed{4\beta-2<\tau<\frac32-2\beta,}
\]

for

\[
\boxed{\frac12<\beta<\frac7{12}}
\]

with fixed positive distance from every boundary.

This remains only a **primitive squarefree component lemma**. Nonprimitive numerator descent, nonreduced gcd layers, squarepart layers, `u=1`, and whole-H5 recombination are not proved here.

---

## 1. Primary Fouvry–Shparlinski source

Primary source:

Étienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. **150.3** (2011), 285–314, DOI `10.4064/aa150-3-5`.

Child-owned primary PDF SHA-256:

`dff49b00d5e506a73ecfeab2fd4ab3ccfdc8ed6f5774c939538ebfedae707cff`.

Printed pp.294–295 define

\[
S(a,q,\beta,L,M,(M_\ell))
=
\sum_{\substack{1\le \ell\le L\\(\ell,q)=1}}
\left|
\sum_{\substack{1\le m\le M_\ell\\(m,q)=1}}
\beta_m e_q(a\overline{\ell m})
\right|,
\]

with

- `(a,q)=1`;
- `1\le M_\ell\le M`;
- one finite complex sequence `\beta=(\beta_m)_{m\le M}`;
- `L,M\le q` in Lemma 2.4.

Lemma 2.4, equation (2.3), gives

\[
S\ll \|\beta\|_\infty q^\varepsilon
\min\left\{
q^{1/8}L^{1/2}M^{1/2}J_L(q)^{1/8}J_M(q)^{1/8},
q^{1/4}L^{3/4}J_M(q)^{1/4},
q^{1/4}M^{3/4}J_L(q)^{1/4}
\right\}.
\]

Lemma 2.3, printed p.294, gives

\[
\sum_{q\sim Q}J_K(q)\ll (K^2Q+K^4)K^\varepsilon.
\]

Using the third Lemma-2.4 branch yields the published Corollary 2.6

\[
\boxed{
Q^{5/4}L^{1/2}M^{3/4}+QLM^{3/4}.
}
\]

Using the second branch and the identical Hölder step gives

\[
\boxed{
Q^{5/4}L^{3/4}M^{1/2}+QL^{3/4}M.
}
\]

The authors explicitly note after Corollary 2.6 that the full Lemma 2.4 produces a series of additional estimates.

---

## 2. Exact Route125 component before theorem attachment

Work at the primitive squarefree root geometry

\[
Q=A=N^{1/2},\qquad M=N^\beta,
\qquad P=N^\tau,\qquad R=N^{\beta-\tau},
\qquad PR\asymp M.
\]

The exact Route125 lifted box is

\[
-\sum_{qb+mf=N}\mu(q)\kappa(m)
\frac{\log b\log f}{\log(mf)}W.
\]

In the Route139 primitive squarefree layer, `m=u` is squarefree and

\[
\kappa(u)
=-\frac{2}{\log u}\sum_{p\mid u}\kappa(u/p)\log p.
\]

Writing `u=pr` gives an exact prime-peel component

\[
\sum_{qb+prf=N}
\mu(q)\kappa(r)
\frac{2\log p\log b\log f}{\log(pr)\log(prf)}W,
\]

with `p` prime, `r` squarefree, and `p\nmid r`.

For fixed `(q,p,r)`, solve

\[
f\equiv N\overline{pr}\pmod q.
\]

If `\Phi_{q,p,r}(x)` denotes the **exact** smooth `f=x` amplitude after substituting

\[
b=(N-prx)/q,
\]

then Poisson gives

\[
\boxed{
\frac1q\sum_{j\in\mathbb Z}
\widehat\Phi_{q,p,r}(j/q)
 e_q(Nj\overline{pr}).
}
\]

The issue audited here is the dependence of `\widehat\Phi` on `q,p,r,j,N`.

---

## 3. Reusable weighted FS lemma

### Lemma G381-A — bounded-variation inner weights are legal in FS Lemma 2.4

Let `\beta_m` be one fixed complex coefficient sequence. For each modulus `q`, primitive numerator `a`, and outer variable `\ell`, let `w_{q,\ell}(m)` be a complex weight on `m\le M` satisfying

\[
\|w_{q,\ell}\|_\infty+\operatorname{Var}(w_{q,\ell})\le V.
\]

Then every Lemma-2.4 / Corollary-2.6 bound remains valid, multiplied by `V`, for

\[
\sum_{\ell}
\left|
\sum_m \beta_m w_{q,\ell}(m)
 e_q(a\overline{\ell m})
\right|.
\]

**Proof.** Put

\[
B_\ell(T)=
\sum_{\substack{m\le T\\(m,q)=1}}
\beta_m e_q(a\overline{\ell m}).
\]

Abel summation gives

\[
\left|\sum_m\beta_m w_{q,\ell}(m)e_q(a\overline{\ell m})\right|
\le
V\max_{T\le M}|B_\ell(T)|.
\]

For each `\ell`, choose a maximizing cutoff `M_\ell`. This is exactly the source’s permitted variable-cutoff family. Apply FS Lemma 2.4 with those `M_\ell`. The source bound is uniform in the cutoff choice, so the same argument remains valid when the maximizing cutoff varies with `q` and `\ell`. ∎

This is the correct theorem-facing abstraction for Route149.

---

## 4. Exact Route125 weight belongs to Lemma G381-A

Define

\[
w_{q,p,j}(r):=
F^{-1}\widehat\Phi_{q,p,r}(j/q)
\]

on a fixed dyadic `r\asymp R` cell.

On the Route125 central/macroscopic support:

\[
pr\asymp M,\qquad x\asymp F,\qquad prx\gg N(\log N)^{-C},
\]

and the complementary share satisfies

\[
qb=N-prx\gg N(\log N)^{-C}.
\]

Hence every logarithm in the exact prime-peel amplitude is `\asymp\log N` up to fixed polylogarithmic factors, and every normalized smooth derivative is polylogarithmic.

Now differentiate the Fourier transform with respect to `r`. The Fourier kernel

\[
e(-jx/q)
\]

has **no `r`-dependence**. Therefore differentiation passes entirely to the smooth Route125 amplitude, giving uniformly in `q,p,j`

\[
\boxed{
\|w_{q,p,j}\|_\infty+\operatorname{Var}_{r\asymp R}(w_{q,p,j})
\ll (\log N)^C.
}
\]

Thus Lemma G381-A applies with the fixed arithmetic sequence

\[
\boxed{
\beta_r=\kappa(r)1_{r\rm\ squarefree}1_{R<r\le2R}.
}
\]

Since

\[
|\kappa(r)|=2^{\omega(r)}\le\tau(r)=N^{o(1)},
\]

the total coefficient/weight cost is `N^{o(1)}`.

**No outer-`p` or `q` dependence enters `\beta_r`.** The entire dependence is analytic and is removed through bounded variation and the source’s `M_\ell` cutoffs.

This proves the exact weight interface that Route149 listed as its main promotion blocker.

---

## 5. Outer prime set, support, and source length hypotheses

After Abel summation, the outer prime contribution is bounded by

\[
\sum_{p\sim P}^{\rm prime}
\left|
\sum_{r\le M_p}\beta_r e_q(Nj\overline{pr})
\right|
\]

up to `N^{o(1)}`.

Now — and only now — enlarge the nonnegative outer sum from primes to all integers `\ell\le2P`. This is legal because primality is an outer restriction after the inner signed absolute value has been formed. The factor `\log p` and outer smooth weights cost only `N^{o(1)}`.

The argument never replaces primes by `\Lambda`, so **no prime powers are introduced**.

In either claimed open FS branch, `\beta>1/2` implies automatically, with fixed margin,

\[
P<Q,\qquad R<Q.
\]

Indeed the lower branch endpoints are strictly above `\beta-1/2` and the upper endpoints are strictly below `1/2`. Hence for sufficiently large `N`,

\[
2P,2R\le q\qquad(q\sim Q),
\]

so FS Lemma 2.4’s exact `L,M\le q` hypothesis is satisfied.

---

## 6. Fixed target and numerator primitivity

The reciprocal phase is

\[
e_q(Nj\overline{pr}).
\]

FS requires a primitive numerator. Therefore this component is exactly restricted to

\[
\boxed{(N,q)=1,\qquad (j,q)=1.}
\]

Then `(Nj,q)=1`, and the source maximum over primitive numerators makes the estimate uniform for the fixed adversarial even target `N`. There is no target averaging.

The squarefree `q` restriction and `\mu(q)` sign can be discarded only after q-level absolute values; the resulting restricted family is bounded by the complete FS modulus average.

Nonprimitive frequencies and nonreduced `(N,q)>1` layers are not certified here.

---

## 7. The `p\mid r` correction

The original squarefree prime peel has `p\nmid r`, which cannot remain inside a fixed `r` coefficient sequence. Remove this condition, apply FS to the unrestricted family, and subtract the added diagonal.

Writing `r=ps`, a crude divisor bound gives the final physical diagonal size

\[
\boxed{N^{1/2+\beta-\tau+o(1)}.}
\]

Its target exponent margin is

\[
\boxed{\Delta_{\rm diag}=\frac12-\beta+\tau.}
\]

Every open Route149 branch forces `\Delta_{\rm diag}>0` with fixed margin.

---

## 8. Frequency restoration is complete

Smooth Poisson decay gives, for every fixed `K`,

\[
\frac1q|\widehat\Phi_{q,p,r}(j/q)|
\ll
\frac FQ(\log N)^C
\left(1+\frac{|j|F}{Q}\right)^{-K}.
\]

Put

\[
H=Q/F=N^{\beta-1/2+o(1)}.
\]

Choose a small fixed `\eta>0`.

For

\[
1\le|j|\le HN^\eta,
\]

the frequency count and Poisson prefactor satisfy

\[
(HN^\eta)(F/Q)=N^\eta.
\]

Thus the main FS estimate only loses `N^\eta`, which can be chosen smaller than the fixed exponent margin.

For

\[
|j|>HN^\eta,
\]

sum absolutely and use the Fourier decay. The complete absolute `q,p,r` family is at most

\[
QPRN^{o(1)}=QMN^{o(1)}=N^{1/2+\beta+o(1)}.
\]

Taking `K` sufficiently large gives any desired fixed power saving on the tail.

Hence no frequency family is missing, and the full smooth nonzero-frequency component inherits a genuine fixed power saving.

---

## 9. Exact windows and exact power margin

### Published Corollary-2.6 orientation

With `L=P`, `M=R`, the two `N`-exponents are

\[
E_{3,1}=\frac58+\frac34\beta-\frac14\tau,
\qquad
E_{3,2}=\frac12+\frac34\beta+\frac14\tau.
\]

Thus

\[
\boxed{3\beta-\frac32<\tau<2-3\beta}
\]

and the exact source exponent margin is

\[
\boxed{
\Delta_3(\beta,\tau)
=\frac14\min\left\{
\tau-\left(3\beta-\frac32\right),
\left(2-3\beta\right)-\tau
\right\}.
}
\]

### Companion second branch

The two exponents are

\[
E_{2,1}=\frac58+\frac12\beta+\frac14\tau,
\qquad
E_{2,2}=\frac12+\beta-\frac14\tau,
\]

so

\[
\boxed{4\beta-2<\tau<\frac32-2\beta}
\]

with exact margin

\[
\boxed{
\Delta_2(\beta,\tau)
=\frac14\min\left\{
\tau-(4\beta-2),
\left(\frac32-2\beta\right)-\tau
\right\}.
}
\]

Let

\[
\Delta_{\rm FS}=\max(\Delta_3,\Delta_2)
\]

over the branches in which the corresponding quantity is positive.

Then the strongest corrected complete primitive-component statement is:

\[
\boxed{
\forall\ 0<\delta<
\min\{\Delta_{\rm FS},\Delta_{\rm diag}\},
\qquad
\mathcal C_{\rm primitive,sqfree}(N)
\ll N^{1-\delta}.
}
\]

Here one first chooses the source `\varepsilon` and the frequency cutoff `\eta` smaller than the remaining margin and then chooses the Fourier-decay order sufficiently large.

The symmetric first branch of FS Lemma 2.4 gives only

\[
\beta<9/16,\qquad 4\beta-2<\tau<2-3\beta,
\]

which lies inside the overlap of the two asymmetric regions and adds no new cells.

---

## 10. Region geometry

Each asymmetric interval is nonempty exactly when

\[
\boxed{\beta<7/12.}
\]

They overlap exactly for

\[
\boxed{\beta<4/7.}
\]

Thus for

\[
1/2<\beta<4/7,
\]

the union is the continuous strip

\[
\boxed{3\beta-\frac32<\tau<\frac32-2\beta.}
\]

At

\[
\beta=10/19
\]

the union is

\[
\boxed{3/38<\tau<17/38.}
\]

At

\[
\beta=13/24
\]

the union is

\[
\boxed{1/8<\tau<5/12.}
\]

At `\beta=4/7` the two open intervals touch at `\tau=2/7`; the equality line has no fixed power saving. At `\beta=7/12` both intervals collapse.

`CHECKER.py` verifies all these identities exactly with rational arithmetic, together with the margin formulas, source-length implications, overlap geometry, first-branch containment, and positivity of the `p\mid r` diagonal margin.

---

## 11. Classification

| Claim | G381 verdict |
|---|---|
| FS Lemmas 2.3–2.4 / Corollary 2.6 | **literature, primary checked** |
| Route149/G377 direct signed-residual windows | **CERTIFIED** |
| exact post-Poisson weight reduces to FS class | **CERTIFIED via bounded variation + Abel + `M_l`** |
| fixed inner coefficient independent of outer p and q | **CERTIFIED** |
| multidimensional post-Poisson Mellin separation required | **NO; unnecessary** |
| outer prime enlargement | **LEGAL after inner absolute value** |
| prime-power correction | **NONE introduced in direct route** |
| `p|r` correction | **power-saving; exact margin recorded** |
| all nonzero-frequency restoration | **CERTIFIED** |
| fixed adversarial N | **LEGAL on primitive component via `max_a`** |
| nonprimitive / nonreduced / squarepart / `u=1` layers | **OPEN / outside scope** |
| whole H5 or Goldbach | **NOT PROVED** |

## Bottom line

The theorem-interface point most likely to fail does **not** fail. Route149 can be promoted at the **primitive squarefree component** level, but its clean reusable statement should be phrased as a bounded-variation weighted extension of FS Lemma 2.4 rather than as an informal Mellin/tensor assertion.

The exact source feature that makes the attachment legal is the variable inner cutoff `M_\ell`: Abel summation converts all exact `(q,p,j)`-dependent smooth Route125 weight into those cutoffs while leaving the signed arithmetic coefficient `\kappa(r)` fixed.

Goldbach remains **OPEN**.
