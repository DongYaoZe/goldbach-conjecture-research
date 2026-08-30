# G380 RESULT — direct FS Lemma 2.4 gives a signed-kappa lower-prime collar

Date: 2026-08-30
Status: **POSITIVE independent hostile duplicate; literature-dependent component lemma. Goldbach OPEN.**

## Verdict

Yes. On the **primitive squarefree Route125 peeled-prime component**, one may legally keep

\[
\kappa(r)=(\mu*\mu)(r)
\]

as the arbitrary coefficient in the **inner** sum of Fouvry–Shparlinski 2011 Lemma 2.4, take the peeled genuine prime `p` as the outer variable, and enlarge primes to integers only **after** the inner signed sum has been formed. This produces a genuine fixed-power component beyond the Bettin–Chandee wall.

At the Route125 root scale

\[
Q=A=N^{1/2},\qquad pr\asymp N^\beta,
\qquad p\asymp P=N^\tau,
\qquad r\asymp R=N^{\beta-\tau},
\]

the exact fixed-power region is

\[
\boxed{
\tau\in
\left(3\beta-\frac32,\,2-3\beta\right)
\cup
\left(4\beta-2,\,\frac32-2\beta\right),
\qquad \frac12<\beta<\frac7{12},
}
\tag{1}
\]

with every boundary understood with a fixed positive margin.

This is a **component theorem only**. It does not prove a whole `beta<7/12` H5 strip, does not cover nonprimitive numerator sectors or the remaining squarepart/gcd anatomies, and does not close Route125 or Goldbach.

## 1. Primary source and exact theorem interface

Primary source:

Étienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), 285–314.

Cached primary PDF SHA-256:

`DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF`.

Printed p.294, Lemma 2.3 gives

\[
\sum_{q\sim Q}J_K(q)\ll (K^2Q+K^4)K^\varepsilon.
\tag{2}
\]

Printed p.295, Lemma 2.4 treats

\[
\mathfrak S(a,q,\boldsymbol\gamma,L,M,(M_\ell))
=
\sum_{\substack{\ell\le L\\(\ell,q)=1}}
\left|
\sum_{\substack{m\le M_\ell\\(m,q)=1}}
\gamma_m e_q(a\overline{\ell m})
\right|
\]

for arbitrary complex `gamma_m`, variable cutoffs `1<=M_ell<=M`, primitive `(a,q)=1`, and `L,M<=q`, with

\[
\mathfrak S\ll \|\gamma\|_\infty q^\varepsilon
\min\left\{
q^{1/8}L^{1/2}M^{1/2}J_L(q)^{1/8}J_M(q)^{1/8},
q^{1/4}L^{3/4}J_M(q)^{1/4},
q^{1/4}M^{3/4}J_L(q)^{1/4}
\right\}.
\tag{3}
\]

Printed pp.295–296, Corollary 2.6 uses the third branch and records

\[
\sum_{q\sim Q}\max_{(a,q)=1}\mathfrak S
\ll \|\gamma\|_\infty Q^\varepsilon
\left(Q^{5/4}L^{1/2}M^{3/4}+QLM^{3/4}\right).
\tag{4}
\]

Immediately afterward the authors explicitly note that the full Lemma 2.4 yields further estimates. G380 uses the equally direct companion coming from the **second** branch.

## 2. Exact Route125 mapping

On the primitive squarefree prime-peel cell, the Route125 nonzero Poisson phase is

\[
e_q(K_h\overline{pr}),
\]

with `q=a~N^(1/2)`, residual squarefree `r`, peeled prime `p`, and fixed adversarial Goldbach target `N` contained in `K_h`.

The legal FS map is

\[
\boxed{
L=P=N^\tau,\qquad M=R=N^{\beta-\tau},\qquad
\gamma_r=\kappa(r)1_{r\text{ squarefree}}\times(\text{bounded smooth mode}).
}
\tag{5}
\]

For squarefree `r`,

\[
|\kappa(r)|=2^{\omega(r)}\le \tau(r)=R^{o(1)},
\]

so the source `l_infinity` norm is subpower.

The outer prime set is enlarged only after the signed inner sum:

\[
\left|\sum_{p\sim P\atop p\rm\ prime} I_p\right|
\le \sum_{p\sim P\atop p\rm\ prime}|I_p|
\le \sum_{\ell\le 2P}|I_\ell|.
\tag{6}
\]

Thus the `kappa(r)` sign is not destroyed before FS cancellation.

## 3. The two exact exponent windows

### Third FS branch / printed Corollary-2.6 orientation

Using (4) with `L=P`, `M=R` gives

\[
\ll N^{o(1)}
\left(Q^{5/4}P^{1/2}R^{3/4}+QPR^{3/4}\right).
\]

At `Q=N^(1/2)` the exponents are

\[
E_{3,1}=\frac58+\frac34\beta-\frac14\tau,
\qquad
E_{3,2}=\frac12+\frac34\beta+\frac14\tau.
\]

Both are `<1` exactly when

\[
\boxed{
3\beta-\frac32<\tau<2-3\beta.
}
\tag{7}
\]

The fixed saving before `N^{o(1)}` losses is

\[
\frac14\min\left\{
\tau-(3\beta-3/2),\ 2-3\beta-\tau
\right\}.
\]

### Second FS branch, absent from the printed corollary

Using the second branch of Lemma 2.4, Hölder, and Lemma 2.3 gives

\[
\sum_{q\sim Q}\max\mathfrak S
\ll N^{o(1)}
\left(Q^{5/4}P^{3/4}R^{1/2}+QP^{3/4}R\right).
\tag{8}
\]

The two root-scale exponents are

\[
E_{2,1}=\frac58+\frac12\beta+\frac14\tau,
\qquad
E_{2,2}=\frac12+\beta-\frac14\tau.
\]

Both are `<1` exactly when

\[
\boxed{
4\beta-2<\tau<\frac32-2\beta.
}
\tag{9}
\]

The fixed saving is

\[
\frac14\min\left\{
\tau-(4\beta-2),\ \frac32-2\beta-\tau
\right\}.
\]

The first `min` branch of Lemma 2.4, averaged with Lemma 2.3, gives only a subset of the overlap of (7) and (9); it adds no new cells.

Both intervals are nonempty exactly when

\[
\boxed{\beta<7/12.}
\]

Thus (1) is the exact direct-FS root-scale collar.

## 4. Source-hypothesis and restoration audit

### `L,M<=q`

Here these conditions are

\[
\tau<\frac12,
\qquad
\beta-\tau<\frac12.
\]

For `beta>1/2`, every fixed-margin point in either interval (7) or (9) automatically satisfies both inequalities with fixed margin.

### Material Poisson frequencies

In the primitive Route125 layer, the nonzero Poisson prefactor is

\[
N/(AM)=N^{1/2-\beta},
\]

while the material frequency count is

\[
H\asymp AM/N=N^{\beta-1/2}.
\]

They cancel at power scale. Hence the exponents in Sections 3 are already the physical exponents after restoring all material nonzero frequencies. Smooth Fourier tails are already negligible by the Route125 setup; the zero mode is closed by Route135 and is not reopened here.

### `p|r`

The exact squarefree peel requires `(p,r)=1`, whereas FS has no `(ell,m)=1` condition. Remove that restriction, apply FS to the unrestricted inner sum, and subtract the added `p|r` sector. Trivially

\[
\sum_{p\sim P}\#\{r\sim R:p|r\}\ll R N^{o(1)}.
\]

After the q-family and Poisson frequency ledger this costs

\[
N^{1/2+\beta-\tau+o(1)}.
\]

It is power-saving whenever `tau>beta-1/2`, which is automatic throughout (1).

### Smooth/tensor weights and variable cutoffs

- A dyadic residual interval is encoded directly in the arbitrary coefficient `gamma_r`.
- Product/end-point restrictions may be represented by the source's allowed variable `M_ell`.
- Coupled smooth weights and Route125 logarithmic denominators are separated by the already-audited Abel/Mellin/tensor procedure.
- Outer prime/log weights are discarded only after the inner signed sum.
- All dyadic, Mellin, and logarithmic family counts are `N^{o(1)}` and are absorbed by a fixed power margin.

### q/frequency dependence

The direct pointwise Lemma 2.4 bound depends on the inner coefficient only through `||gamma||_infinity`, while `J_K(q)` is coefficient-independent. Thus bounded smooth coefficient modes depending on fixed outer parameters `(q,h)` remain legal when the pointwise inequality is summed over q.

## 5. Primitive numerator and fixed adversarial N

The FS source requires a primitive numerator. On this component the exact condition is

\[
(K_h,q)=1,
\]

or, with `K_h=Nh` in the root normalization,

\[
(N,q)=1,\qquad(h,q)=1.
\]

FS is uniform in the primitive numerator and the q-average allows a maximum over it. Therefore the prescribed even Goldbach target `N` stays fixed; there is no average over N.

Nonprimitive frequencies are **not** included. Descending by `D=(K_h,q)` changes the modulus to `q/D`, after which `P,R<=q/D` may fail. Those layers require separate anatomy and cannot be silently imported into this component lemma.

## 6. Geometry and scope

For `1/2<beta<4/7`, the two intervals overlap, so the direct-FS component is continuous from

\[
3\beta-\frac32<\tau<\frac32-2\beta.
\]

At `beta=4/7`, the open intervals touch at `tau=2/7`, but the equality point has no fixed-power margin. For `4/7<beta<7/12`, two disjoint collars remain.

Checkpoints:

\[
\beta=10/19:\quad
I_3=(3/38,8/19),\qquad I_2=(2/19,17/38),
\]

\[
\beta=13/24:\quad
I_3=(1/8,3/8),\qquad I_2=(1/6,5/12).
\]

Hence the mechanism remains nonempty beyond the Route143 `13/24` component endpoint and all the way up to `beta<7/12` on suitable medium/lower peeled-prime cells.

This statement must **not** be read as deletion of every peeled-prime cell at those beta values. Cells outside (1), nonprimitive numerator sectors, other gcd/squarepart layers, and whole-box recombination remain open.

## 7. Independent duplicate status

G380 wrote its provisional derivation and verdict into `TRACE.md` **before** reading G377, as required. Only afterward was G377 opened.

The post-blind comparison found exact agreement on the source map, both exponent windows, `beta<7/12`, the first-branch no-extension, the `p|r` correction, primitive fixed-N quantifiers, and the nonprimitive descent limitation. G377 RESULT SHA-256 is

`821644D6DC4EED3B9A2D7F063E3FE60E9918BCAEE25D7E5FE6557315C342E997`.

Thus G380 independently hostile-confirms the same direct-FS component mechanism.

## 8. Reproducibility

`outputs/G380/check_fs_collar.py` uses exact rational arithmetic to verify the exponent algebra, window equivalences, source-length conditions, `p|r` margin, and the fact that the first FS branch adds no cells.

Final checker SHA-256:

`3FF8DE5E96E8683A92C979FDCE4A7F3787A7F834920CA9B659F7D7DBD2661010`.

The full blind derivation, source provenance, page-level checks, and post-blind comparison are preserved in `outputs/G380/TRACE.md`.

## Classification

- FS Lemmas 2.3–2.4 / Corollary 2.6: **literature**.
- Direct second-branch Hölder consequence: **proved from the cited source inequalities**.
- Route125 mapping and fixed-power region (1), restricted to the primitive squarefree peeled-prime component: **literature-dependent proved component lemma, independently duplicated**.
- Whole prime-peel anatomy / whole H5 strip / Goldbach: **open**.

**Goldbach remains OPEN.**
